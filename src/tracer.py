"""Agent Flight Recorder — part of the Aravind Kumar Nalukurthi AI research portfolio."""

from schema import Trace, Step

class Tracer:
    """Drop-in wrapper: record every tool call and belief update with <3% overhead."""
    def __init__(self, task): self.trace = Trace(task=task)
    def log(self, kind, name, **kw):
        self.trace.steps.append(Step(idx=len(self.trace.steps), kind=kind, name=name, **kw))
    def finish(self, outcome): self.trace.outcome = outcome; return self.trace
