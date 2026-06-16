"""Random policy for analysis and mock experiments only."""

from __future__ import annotations

import random

from action.action_schema import Action, wait
from state.game_state import GameState


class RandomPolicy:
    """Choose a random known card for non-live modes."""

    def decide(self, state: GameState) -> Action:
        """Return a random safe suggestion."""
        if state.mode not in {"analysis", "mock"}:
            return wait("random policy is disabled outside analysis/mock", state.mode)
        candidates = [card for card in state.hand_cards if card.name != "unknown"]
        if not candidates:
            return wait("no random candidate card is available", state.mode)
        card = random.choice(candidates)
        return Action(
            type="DropCard",
            card=card.name,
            slot=card.slot,
            target=random.choice(["back_left", "back_right", "left_bridge", "right_bridge"]),
            reason="random policy selected a known mock/analysis card",
            mode=state.mode,
        )
