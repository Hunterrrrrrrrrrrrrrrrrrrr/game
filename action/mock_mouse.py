"""Mock action executor constrained to the built-in mock_game surface."""

from __future__ import annotations

from action.action_schema import Action
from app.modes import RunMode


def execute_mock_action(action: Action, mode: RunMode) -> Action:
    """Mark an action as executed only for the mock mode."""
    if mode == RunMode.LIVE_DISABLED:
        print("Safety: live_disabled mode blocks all execution.")
        action.executed = False
        return action
    if mode == RunMode.ANALYSIS:
        print("Analysis mode is dry-run only. No mock click executed.")
        action.executed = False
        return action
    if mode != RunMode.MOCK:
        raise ValueError(f"Unsupported mode for mock executor: {mode}")
    print(f"Mock executor accepted action {action.type} for target {action.target}.")
    action.executed = action.type == "DropCard"
    return action
