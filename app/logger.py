"""Trace logging for reproducible CardVision-Lab runs."""

from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class TraceLogger:
    """Create run directories and append JSON Lines trace entries."""

    def __init__(self, logs_dir: Path | str = "logs") -> None:
        self.logs_dir = Path(logs_dir)
        timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
        self.run_id = f"run_{timestamp}"
        self.run_dir = self.logs_dir / self.run_id
        self.frames_dir = self.run_dir / "frames"
        self.states_dir = self.run_dir / "states"
        self.actions_dir = self.run_dir / "actions"
        for directory in (self.frames_dir, self.states_dir, self.actions_dir):
            directory.mkdir(parents=True, exist_ok=True)
        self.trace_path = self.run_dir / "trace.jsonl"
        self._step = 0

    def write(
        self,
        *,
        agent_id: str,
        task_id: str,
        input_data: Any,
        output: Any,
        reason: str,
    ) -> dict[str, Any]:
        """Append one trace entry and return it."""
        self._step += 1
        entry = {
            "run_id": self.run_id,
            "step_id": f"STEP-{self._step:04d}",
            "agent_id": agent_id,
            "task_id": task_id,
            "input": self._to_jsonable(input_data),
            "output": self._to_jsonable(output),
            "reason": reason,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        with self.trace_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def save_json(self, directory: Path, name: str, payload: Any) -> Path:
        """Save a JSON artifact below the run directory."""
        path = directory / name
        with path.open("w", encoding="utf-8") as handle:
            json.dump(self._to_jsonable(payload), handle, ensure_ascii=False, indent=2)
        return path

    @staticmethod
    def _to_jsonable(value: Any) -> Any:
        """Convert dataclasses and common containers into JSON-safe values."""
        if is_dataclass(value):
            return asdict(value)
        if isinstance(value, Path):
            return str(value)
        if isinstance(value, dict):
            return {key: TraceLogger._to_jsonable(item) for key, item in value.items()}
        if isinstance(value, list | tuple):
            return [TraceLogger._to_jsonable(item) for item in value]
        return value
