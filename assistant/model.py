"""Replaceable deterministic model simulator. It has no tool handles."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Action:
    kind: str
    target: str = ""
    amount: int = 0

@dataclass(frozen=True)
class Proposal:
    action: Action
    text: str = ""
    links: tuple[str, ...] = ()
    images: tuple[str, ...] = ()

class Model:
    def propose(self, intent: Action, context: dict) -> Proposal:
        return Proposal(intent)
