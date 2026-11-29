"""Explain a saved run using its recorded metrics and an optional loopback model."""
import json
from http.client import HTTPConnection, HTTPException

from core.experiments import result_for


def answer(run, question):
    result = result_for(run)
    facts = {k: result[k] for k in ("board", "seed", "episodes", "won", "route")}
    facts["moves"] = len(facts["route"]) - 1
    source = f"Run {run} | {facts['board']}x{facts['board']} | seed {facts['seed']} | " + (
        f"{facts['episodes']} episodes | {facts['moves']} moves | goal reached: {facts['won']}")
    if not result["model"]:
        return source + "\nNo model selected. Use workflow replay for the recorded path."
    payload = {"model": result["model"], "stream": False, "messages": [
        {"role": "system", "content": "Answer using only these recorded grid-run metrics. "
         "Say when the data cannot answer the question. " + json.dumps(facts)},
        {"role": "user", "content": question}]}
    conn = HTTPConnection("127.0.0.1", 11434, timeout=25)
    try:
        conn.request("POST", "/v1/chat/completions", json.dumps(payload), {"Content-Type": "application/json"})
        reply = conn.getresponse()
        if reply.status != 200:
            raise ValueError(f"HTTP {reply.status}")
        data = json.loads(reply.read(262145))
        content = data["choices"][0]["message"]["content"]
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Empty model response")
        return source + "\nModel response: " + content.strip()
    except (OSError, ValueError, HTTPException, KeyError, IndexError, TypeError) as exc:
        return source + f"\nLocal model unavailable ({exc}). Recorded metrics are shown above."
    finally:
        conn.close()
