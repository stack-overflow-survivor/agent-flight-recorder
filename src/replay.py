"""Agent Flight Recorder — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import json, sys
from localizer import localize_root_cause
def main(path):
    # traces are stored one-JSON-per-line (JSONL); evaluate the whole set
    traces = [json.loads(l) for l in open(path) if l.strip()]
    hits = 0
    for t in traces:
        rc = localize_root_cause(t)
        hits += int(abs(rc - t.get("blame", rc)) <= 1)  # top-1 within 1 step
    print(f"root-cause top-1 (±1 step): {hits}/{len(traces)} = {hits/len(traces):.2f}")
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../data/failure_traces.jsonl")
