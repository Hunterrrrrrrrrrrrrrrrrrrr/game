"""Tests for the MVP rule policy."""

from policy.rule_policy import RulePolicy
from state.card import Card
from state.game_state import build_game_state


def make_state(**kwargs):
    """Create a default state for policy tests."""
    data = {
        "source": "test",
        "mode": "analysis",
        "hand_cards": [Card(name="knight", slot=0, confidence=0.95)],
        "elixir": 4,
        "in_battle": True,
    }
    data.update(kwargs)
    return build_game_state(**data)


def test_not_in_battle_outputs_noop() -> None:
    """Policy returns NoOp outside battle."""
    action = RulePolicy().decide(make_state(in_battle=False))
    assert action.type == "NoOp"


def test_low_confidence_outputs_wait() -> None:
    """Policy waits for uncertain states."""
    state = make_state(hand_cards=[Card(name="unknown", slot=i, confidence=0.0) for i in range(4)])
    action = RulePolicy().decide(state)
    assert action.type == "Wait"
    assert "low confidence" in action.reason


def test_enough_elixir_and_card_outputs_dropcard() -> None:
    """Policy drops the first known card when elixir is sufficient."""
    action = RulePolicy().decide(make_state(elixir=3))
    assert action.type == "DropCard"
    assert action.card == "knight"
    assert action.target == "back_left"


def test_low_elixir_outputs_wait() -> None:
    """Policy waits when elixir is below threshold."""
    action = RulePolicy().decide(make_state(elixir=2))
    assert action.type == "Wait"
    assert "below 3" in action.reason
