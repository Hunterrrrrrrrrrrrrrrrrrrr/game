"""Tests for GameState construction and serialization."""

import json

from state.card import Card
from state.game_state import build_game_state


def test_game_state_json_serialization() -> None:
    """GameState can be serialized to JSON."""
    state = build_game_state(
        source="sample",
        mode="analysis",
        hand_cards=[Card(name="knight", slot=0, confidence=0.9)],
        elixir=3,
    )
    encoded = json.dumps(state.to_dict())
    assert "knight" in encoded


def test_low_confidence_uncertain() -> None:
    """Low average card confidence marks the state uncertain."""
    state = build_game_state(
        source="sample",
        mode="analysis",
        hand_cards=[Card(name="unknown", slot=i, confidence=0.0) for i in range(4)],
        elixir=None,
        low_confidence_threshold=0.6,
    )
    assert state.uncertain is True
