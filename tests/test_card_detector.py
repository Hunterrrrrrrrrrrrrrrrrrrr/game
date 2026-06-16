"""Tests for card detector and template matching."""

from pathlib import Path

import cv2
import numpy as np

from vision.card_detector import detect_hand_cards


def config() -> dict[str, object]:
    """Return a compact detector config for synthetic frames."""
    return {
        "regions": {
            "hand_cards": {"x1": 0.0, "y1": 0.0, "x2": 1.0, "y2": 1.0},
        },
        "vision": {
            "card_match_threshold": 0.80,
        },
    }


def test_no_templates_returns_unknown(tmp_path: Path) -> None:
    """Detector returns unknown when templates are absent."""
    frame = np.zeros((40, 80, 3), dtype=np.uint8)
    cards = detect_hand_cards(frame, config(), tmp_path / "missing")
    assert [card.name for card in cards] == ["unknown"] * 4


def test_mock_template_returns_card_name(tmp_path: Path) -> None:
    """Detector can match a simple mock template."""
    templates = tmp_path / "templates"
    templates.mkdir()
    frame = np.zeros((40, 80, 3), dtype=np.uint8)
    frame[:, :20] = (255, 255, 255)
    template = np.full((40, 20, 3), 255, dtype=np.uint8)
    cv2.imwrite(str(templates / "mock_card.png"), template)
    cards = detect_hand_cards(frame, config(), templates)
    assert cards[0].name == "mock_card"
