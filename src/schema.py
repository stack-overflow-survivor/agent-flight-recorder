"""Agent Flight Recorder — part of the Aravind Kumar Nalukurthi AI research portfolio."""

from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional

@dataclass
class Step:
    idx: int
    kind: str                 # 'tool_call' | 'observation' | 'belief_update' | 'decision'
    name: str
    args: Dict[str, Any] = field(default_factory=dict)
    observation: Optional[str] = None
    belief_delta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Trace:
    task: str
    steps: List[Step] = field(default_factory=list)
    outcome: str = "unknown"
    def to_dict(self): return {"task": self.task, "outcome": self.outcome,
                               "steps": [asdict(s) for s in self.steps]}
