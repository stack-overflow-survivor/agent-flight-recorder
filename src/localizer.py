"""Agent Flight Recorder — part of the Aravind Kumar Nalukurthi AI research portfolio."""

def localize_root_cause(trace):
    """Replay a trace and return the earliest step whose belief_delta
    contradicts a prior observation — the first-wrong-decision heuristic,
    a lightweight stand-in for the judge-model localizer."""
    beliefs = {}
    for step in trace["steps"]:
        for k, v in step.get("belief_delta", {}).items():
            if k in beliefs and beliefs[k] != v and step.get("observation") is None:
                return step["idx"]
            beliefs[k] = v
    # fallback: first tool_call preceding an eventual failure
    for step in trace["steps"]:
        if step["kind"] == "tool_call":
            return step["idx"]
    return 0
