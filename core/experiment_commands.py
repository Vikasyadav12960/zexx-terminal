import json
from pathlib import Path

from core.experiments import load_space, logs, recent, result_for, save_space, start_job, stop_job
from core.grid_workflow import replay
from core.run_questions import answer


def configure(commands):
    spaces = commands.add_parser("workspace", help="save or reopen an experiment workspace")
    ops = spaces.add_subparsers(dest="action", required=True)
    save = ops.add_parser("save")
    save.add_argument("name")
    save.add_argument("--project", type=Path, default=Path.cwd())
    save.add_argument("--model", default="", help="optional installed local chat model")
    save.add_argument("--board", type=int, default=5)
    save.add_argument("--seed", type=int, default=7)
    save.add_argument("--episodes", type=int, default=500)
    ops.add_parser("open").add_argument("name")
    flow = commands.add_parser("workflow", help="train, evaluate and replay grid navigation").add_subparsers(dest="action", required=True)
    flow.add_parser("run").add_argument("name")
    flow.add_parser("replay").add_argument("run")
    ask = flow.add_parser("ask")
    ask.add_argument("run")
    ask.add_argument("question")
    jobs = commands.add_parser("jobs", help="inspect or stop background runs").add_subparsers(dest="action", required=True)
    jobs.add_parser("list")
    jobs.add_parser("logs").add_argument("run")
    jobs.add_parser("stop").add_argument("run")


def execute(args):
    if args.command == "workspace":
        if args.action == "save":
            save_space(args.name, args.project, args.model, args.board, args.seed, args.episodes)
        return json.dumps(load_space(args.name), indent=2)
    if args.command == "jobs":
        if args.action == "list":
            return "\n".join(f"{r['id']}  {r['name']}  {r['status']}" for r in recent()) or "No jobs yet."
        if args.action == "stop":
            return stop_job(args.run)
        return "\n".join(logs(args.run)) or "Waiting for worker."
    if args.action == "run":
        return start_job(args.name)
    if args.action == "ask":
        return answer(args.run, args.question)
    return replay(result_for(args.run))
