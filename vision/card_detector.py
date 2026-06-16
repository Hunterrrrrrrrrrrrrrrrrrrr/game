"""Hand card detector based on normalized regions and template matching."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

from capture.calibration import region_to_pixel
from state.card import Card
from vision.template_matcher import match_card_template


def detect_hand_cards(
    frame: np.ndarray,
    config: dict[str, Any],
    templates_dir: Path | str = Path("assets/card_templates"),
) -> list[Card]:
    """Detect four hand card slots from a frame."""
    height, width = frame.shape[:2]
    region = config["regions"]["hand_cards"]
    x1, y1, x2, y2 = region_to_pixel(region, width, height)
    hand = frame[y1:y2, x1:x2]
    if hand.size == 0:
        raise ValueError("Configured hand_cards region produced an empty crop.")

    slot_width = hand.shape[1] // 4
    cards: list[Card] = []
    for slot in range(4):
        start = slot * slot_width
        end = hand.shape[1] if slot == 3 else (slot + 1) * slot_width
        slot_image = hand[:, start:end]
        name, confidence = match_card_template(slot_image, templates_dir)
        threshold = float(config.get("vision", {}).get("card_match_threshold", 0.80))
        if confidence < threshold:
            name = "unknown"
        cards.append(Card(name=name, slot=slot, confidence=confidence))
    return cards
