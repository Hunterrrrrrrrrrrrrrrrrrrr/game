"""OpenCV template matching for card slot images."""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np


SUPPORTED_TEMPLATE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp"}


def match_card_template(
    slot_image: np.ndarray,
    templates_dir: Path | str = Path("assets/card_templates"),
) -> tuple[str, float]:
    """Return the best template name and confidence for a card slot.

    When no templates are available, this safely returns ``("unknown", 0.0)``.
    """
    template_root = Path(templates_dir)
    if not template_root.exists():
        return "unknown", 0.0
    template_paths = sorted(
        path
        for path in template_root.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_TEMPLATE_EXTENSIONS
    )
    if not template_paths:
        return "unknown", 0.0

    best_name = "unknown"
    best_score = 0.0
    slot_gray = cv2.cvtColor(slot_image, cv2.COLOR_BGR2GRAY)
    slot_h, slot_w = slot_gray.shape[:2]
    for template_path in template_paths:
        template = cv2.imread(str(template_path), cv2.IMREAD_GRAYSCALE)
        if template is None:
            continue
        resized = cv2.resize(template, (slot_w, slot_h), interpolation=cv2.INTER_AREA)
        result = cv2.matchTemplate(slot_gray, resized, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, _ = cv2.minMaxLoc(result)
        if float(max_val) > best_score:
            best_score = float(max_val)
            best_name = template_path.stem
    return best_name, max(0.0, min(1.0, best_score))
