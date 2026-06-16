"""Minimal rule-based policy for safe action suggestions."""

from __future__ import annotations

from action.action_schema import Action, noop, wait
from state.game_state import GameState


class RulePolicy:
    """Small deterministic policy used by the MVP pipeline."""

    def decide(self, state: GameState) -> Action:
        """Return a policy action with a human-readable reason."""
        if not state.in_battle:
            return noop("not in battle screen", state.mode)
        if state.uncertain:
            return wait("low confidence in detected hand cards", state.mode)
        if state.elixir is None:
            return wait("elixir is unknown", state.mode)
        if state.elixir < 3:
            return wait("elixir is below 3", state.mode)
        for card in state.hand_cards:
            if card.name != "unknown":
                return Action(
                    type="DropCard",
                    card=card.name,
                    slot=card.slot,
                    target="back_left",
                    reason="elixir is at least 3 and a known card is available",
                    mode=state.mode,
                )
        return wait("no known card is available", state.mode)
