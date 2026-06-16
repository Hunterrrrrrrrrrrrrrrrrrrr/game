"""Run mode definitions and safety gates for CardVision-Lab."""

from enum import StrEnum


class RunMode(StrEnum):
    """Supported execution modes.

    ``live_disabled`` is intentionally non-operational. It exists only to make
    the safety boundary explicit.
    """

    ANALYSIS = "analysis"
    MOCK = "mock"
    LIVE_DISABLED = "live_disabled"


def validate_mode(mode: str) -> RunMode:
    """Return a supported run mode or raise a clear error."""
    try:
        return RunMode(mode)
    except ValueError as exc:
        allowed = ", ".join(item.value for item in RunMode)
        raise ValueError(f"Unsupported mode '{mode}'. Allowed modes: {allowed}") from exc


def safety_message(mode: RunMode) -> str:
    """Return the safety message associated with a mode."""
    if mode == RunMode.LIVE_DISABLED:
        return "live_disabled mode never controls real game windows."
    if mode == RunMode.ANALYSIS:
        return "analysis mode prints suggestions only; no click is executed."
    return "mock mode may only target the built-in mock_game surface."
