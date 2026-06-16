"""GameState assembly and serialization."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any

from state.card import Card


@dataclass(slots=True)
class GameState:
    """Unified state consumed by policy layers."""

    timestamp: str
    source: str
    mode: str
    in_battle: bool
    elixir: int | None
    hand_cards: list[Card] = field(default_factory=list)
    confidence: float = 0.0
    uncertain: bool = False
    last_action: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dictionary."""
        return asdict(self)


def build_game_state(
    *,
    source: str,
    mode: str,
    hand_cards: list[Card],
    elixir: int | None,
    in_battle: bool = True,
    low_confidence_threshold: float = 0.60,
    last_action: dict[str, Any] | None = None,
) -> GameState:
    """Build a GameState from vision output."""
    confidence = (
        sum(card.confidence for card in hand_cards) / len(hand_cards)
        if hand_cards
        else 0.0
    )
    uncertain = bool(hand_cards) and confidence < low_confidence_threshold
    return GameState(
        timestamp=datetime.now(timezone.utc).isoformat(),
        source=source,
        mode=mode,
        in_battle=in_battle,
        elixir=elixir,
        hand_cards=hand_cards,
        confidence=confidence,
        uncertain=uncertain,
        last_action=last_action,
    )
