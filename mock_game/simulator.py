"""Mock state generator for safe strategy demonstrations."""

from __future__ import annotations

from state.card import Card
from state.game_state import GameState, build_game_state


def generate_mock_state(mode: str = "mock") -> GameState:
    """Generate a deterministic mock state with four hand cards."""
    cards = [
        Card(name="knight", slot=0, cost=3, confidence=0.95),
        Card(name="archers", slot=1, cost=3, confidence=0.90),
        Card(name="unknown", slot=2, cost=None, confidence=0.0),
        Card(name="giant", slot=3, cost=5, confidence=0.88),
    ]
    return build_game_state(
        source="mock_game.simulator",
        mode=mode,
        hand_cards=cards,
        elixir=5,
        in_battle=True,
        low_confidence_threshold=0.60,
    )
