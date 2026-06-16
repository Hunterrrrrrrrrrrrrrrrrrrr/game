"""Card model used by vision and policy layers."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(slots=True)
class Card:
    """Detected card information for one hand slot."""

    name: str
    slot: int
    cost: int | None = None
    confidence: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dictionary."""
        return asdict(self)
