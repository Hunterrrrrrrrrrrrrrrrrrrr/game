"""Dry-run action executor that never clicks windows."""

from __future__ import annotations

from action.action_schema import Action
from app.modes import RunMode


def execute_dry_run(action: Action, mode: RunMode) -> Action:
    """Print an action suggestion without executing any click."""
    if mode == RunMode.LIVE_DISABLED:
        print("Safety: live_disabled mode is non-operational. No action executed.")
        action.executed = False
        return action
    if mode == RunMode.ANALYSIS:
        print("Suggested action:")
        print(action.type)
        print("\nReason:")
        print(action.reason)
        print("\nMode:")
        print("analysis only, no real click executed")
        action.executed = False
        return action
    print("Mock mode action prepared; real game windows are never controlled.")
    action.executed = False
    return action
