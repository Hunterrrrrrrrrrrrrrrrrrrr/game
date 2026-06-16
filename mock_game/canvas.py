"""Simple mock canvas for visualizing suggested drop actions."""

from __future__ import annotations

from action.action_schema import Action


class MockCanvas:
    """Text-mode mock canvas used by the MVP."""

    def __init__(self) -> None:
        self.markers: list[dict[str, str | None]] = []

    def apply_action(self, action: Action) -> dict[str, object]:
        """Record a marker for a mock DropCard action."""
        if action.type == "DropCard":
            marker = {"card": action.card, "target": action.target}
            self.markers.append(marker)
            print(f"Mock canvas marker: {marker}")
        else:
            print(f"Mock canvas received {action.type}; no marker drawn.")
        return {"markers": self.markers}
