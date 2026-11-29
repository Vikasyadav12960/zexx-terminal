"""A seeded grid-navigation experiment with a tabular Q-learning policy."""
import json
import random
import sys

import psutil

from core.experiments import database, finish, get_run, log


def train(spec, checkpoint):
    n = spec["board"]
    rng = random.Random(spec["seed"])
    goal = n * n - 1
    transitions = []
    for state in range(n * n):
        y, x = divmod(state, n)
        transitions.append([s for ok, s in ((x > 0, state-1), (x+1 < n, state+1),
                                            (y > 0, state-n), (y+1 < n, state+n)) if ok])
    q = [{dest: 0.0 for dest in choices} for choices in transitions]
    for episode in range(spec["episodes"]):
        if episode % 16 == 0:
            checkpoint()
        state = 0
        for _ in range(4 * n * n):
            choices = q[state]
            dest = rng.choice(list(choices)) if rng.random() < 0.25 else max(choices, key=choices.get)
            target = 10 if dest == goal else -1 + 0.95 * max(q[dest].values())
            choices[dest] += 0.4 * (target - choices[dest])
            state = dest
            if state == goal:
                break
    return [max(row, key=row.get) for row in q]


def evaluate(policy, board):
    route = [0]
    visited = {0}
    while route[-1] != board * board - 1:
        state = policy[route[-1]]
        route.append(state)
        if state in visited:
            break
        visited.add(state)
    return route


def replay(result):
    n = result["board"]
    return " -> ".join(f"({s // n},{s % n})" for s in result["route"])


def worker(run):
    proc = psutil.Process()
    try:
        with database() as db:
            started = db.execute("UPDATE runs SET status='running',pid=?,birth=? WHERE id=? AND status='queued'",
                                 (proc.pid, proc.create_time(), run)).rowcount
        if not started:
            if get_run(run)["status"] == "stopping":
                finish(run, "stopped", "Stopped before starting.")
            return
        spec = json.loads(get_run(run)["spec"])
        def checkpoint():
            if get_run(run)["status"] == "stopping":
                raise InterruptedError
        log(run, f"Train: {spec['episodes']} episodes, seed {spec['seed']}")
        policy = train(spec, checkpoint)
        checkpoint()
        route = evaluate(policy, spec["board"])
        won = route[-1] == spec["board"] ** 2 - 1
        log(run, f"Evaluate: goal reached={won}, moves={len(route)-1}")
        result = {**spec, "policy": policy, "route": route, "won": won}
        finish(run, "completed", "Saved policy and replay.", result)
    except InterruptedError:
        finish(run, "stopped", "Stopped by user.")
    except Exception as exc:
        finish(run, "failed", f"{type(exc).__name__}: {exc}")


if __name__ == "__main__":
    worker(sys.argv[1])
