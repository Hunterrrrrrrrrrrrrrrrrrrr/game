"""Policy evaluator stub for future offline experiments."""

from __future__ import annotations

from action.action_schema import Action
from state.game_state import GameState


def evaluate_action(state: GameState, action: Action) -> dict[str, object]:
    """Return a basic evaluation record for traceability."""
    return {
        "state_confidence": state.confidence,
        "action_type": action.type,
        "accepted": action.type in {"DropCard", "Wait", "NoOp"},
    }
