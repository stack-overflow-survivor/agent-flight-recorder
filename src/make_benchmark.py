"""Agent Flight Recorder — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import json, os, random
FAMILIES = ["web-research", "spreadsheet-repair", "code-fix", "booking"]
def synth_trace(seed):
    random.seed(seed); n = random.randint(8, 40)
    bug_at = random.randint(1, n // 2)
    steps = []
    for i in range(n):
        steps.append({"idx": i, "kind": "tool_call" if i % 2 == 0 else "belief_update",
                      "name": random.choice(["search", "read", "write", "plan"]),
                      "observation": None if i == bug_at else "ok",
                      "belief_delta": {"goal": "wrong" if i >= bug_at else "right"}})
    return {"task": random.choice(FAMILIES), "outcome": "fail", "steps": steps, "blame": bug_at}
def main(out="data", n=300):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "failure_traces.jsonl"), "w") as f:
        for i in range(n): f.write(json.dumps(synth_trace(i)) + "\n")
    print(f"wrote {n} traces")
if __name__ == "__main__": main()
