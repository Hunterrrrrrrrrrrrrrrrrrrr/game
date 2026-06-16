"""Safe window capture placeholder.

This module intentionally does not implement real game window capture or
automation. Future extensions must preserve the safety boundary documented in
docs/SAFETY.md.
"""


def capture_window_stub() -> None:
    """Raise a clear error for unsupported real-window capture."""
    raise NotImplementedError(
        "Window capture is disabled in this MVP and must not target real games."
    )
