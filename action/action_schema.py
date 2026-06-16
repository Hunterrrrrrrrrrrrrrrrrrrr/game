"""Action model for policy suggestions and mock execution."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any
from uuid import uuid4


@dataclass(slots=True)
class Action:
    """Policy output action.

    In analysis mode this is only a suggestion. Real game control is not
    supported by this project.
    """

    type: str
    reason: str
    mode: str
    action_id: str = field(default_factory=lambda: f"ACT-{uuid4().hex[:12]}")
    card: str | None = None
    slot: int | None = None
    target: str | None = None
    executed: bool = False

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dictionary."""
        return asdict(self)


def noop(reason: str, mode: str) -> Action:
    """Create a NoOp action."""
    return Action(type="NoOp", reason=reason, mode=mode)


def wait(reason: str, mode: str) -> Action:
    """Create a Wait action."""
    return Action(type="Wait", reason=reason, mode=mode)
