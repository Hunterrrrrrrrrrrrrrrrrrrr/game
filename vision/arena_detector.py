"""Arena region detector placeholder for first-phase MVP."""

from __future__ import annotations

from typing import Any

import numpy as np

from capture.calibration import region_to_pixel


def detect_arena(frame: np.ndarray, config: dict[str, Any]) -> dict[str, Any]:
    """Return the configured arena region and a conservative battle flag."""
    height, width = frame.shape[:2]
    pixels = region_to_pixel(config["regions"]["arena"], width, height)
    return {"region": pixels, "in_battle": True, "confidence": 1.0}
