"""Tests for normalized coordinate conversion."""

from capture.calibration import norm_to_pixel, region_to_pixel


def test_norm_to_pixel() -> None:
    """Normalized points convert to expected pixels."""
    assert norm_to_pixel(0.5, 0.25, 1000, 800) == (500, 200)


def test_region_to_pixel() -> None:
    """Normalized regions convert to pixel bounds."""
    region = {"x1": 0.1, "y1": 0.2, "x2": 0.9, "y2": 0.8}
    assert region_to_pixel(region, 1000, 500) == (100, 100, 900, 400)
