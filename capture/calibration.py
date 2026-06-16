"""Coordinate calibration helpers using normalized screen coordinates."""

from __future__ import annotations

from typing import Mapping


def norm_to_pixel(norm_x: float, norm_y: float, width: int, height: int) -> tuple[int, int]:
    """Convert a normalized point to integer pixel coordinates."""
    if not 0.0 <= norm_x <= 1.0 or not 0.0 <= norm_y <= 1.0:
        raise ValueError("Normalized coordinates must be within [0.0, 1.0].")
    return round(norm_x * width), round(norm_y * height)


def region_to_pixel(region: Mapping[str, float], width: int, height: int) -> tuple[int, int, int, int]:
    """Convert a normalized rectangular region to pixel bounds."""
    required = ("x1", "y1", "x2", "y2")
    missing = [key for key in required if key not in region]
    if missing:
        raise ValueError(f"Region is missing keys: {', '.join(missing)}")
    x1, y1 = norm_to_pixel(float(region["x1"]), float(region["y1"]), width, height)
    x2, y2 = norm_to_pixel(float(region["x2"]), float(region["y2"]), width, height)
    if x2 <= x1 or y2 <= y1:
        raise ValueError("Region must have x2 > x1 and y2 > y1.")
    return x1, y1, x2, y2
