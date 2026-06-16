"""Command-line pipeline for CardVision-Lab."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import Any

import yaml

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from action.dry_run import execute_dry_run
from action.mock_mouse import execute_mock_action
from app.logger import TraceLogger
from app.modes import RunMode, safety_message, validate_mode
from capture.image_reader import load_image
from mock_game.canvas import MockCanvas
from mock_game.simulator import generate_mock_state
from policy.rule_policy import RulePolicy
from state.game_state import build_game_state
from vision.arena_detector import detect_arena
from vision.card_detector import detect_hand_cards
from vision.elixir_detector import estimate_elixir


def load_config(path: Path | str) -> dict[str, Any]:
    """Load YAML configuration."""
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config file does not exist: {config_path}")
    with config_path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if data.get("run", {}).get("allow_live_game_control") is not False:
        raise ValueError("Config must set run.allow_live_game_control: false")
    return data


def run_analysis(input_path: Path, config: dict[str, Any], logger: TraceLogger) -> None:
    """Run one-frame analysis pipeline."""
    frame = load_image(input_path)
    frame_copy_path = logger.frames_dir / input_path.name
    shutil.copy2(input_path, frame_copy_path)
    logger.write(
        agent_id="A3-CAPTURE",
        task_id="T1.1",
        input_data=str(input_path),
        output={"frame_path": str(frame_copy_path), "shape": list(frame.shape)},
        reason="loaded offline screenshot for analysis",
    )

    cards = detect_hand_cards(frame, config)
    elixir = estimate_elixir(frame, config)
    arena = detect_arena(frame, config)
    vision_output = {
        "hand_cards": [card.to_dict() for card in cards],
        "elixir": elixir,
        "arena": arena,
    }
    logger.write(
        agent_id="A2-VISION",
        task_id="T2",
        input_data=str(frame_copy_path),
        output=vision_output,
        reason="detected hand slots, estimated elixir, and mapped arena",
    )

    state = build_game_state(
        source=str(input_path),
        mode=RunMode.ANALYSIS.value,
        hand_cards=cards,
        elixir=elixir,
        in_battle=bool(arena["in_battle"]),
        low_confidence_threshold=float(config["vision"]["low_confidence_threshold"]),
    )
    state_path = logger.save_json(logger.states_dir, "state_0001.json", state)
    logger.write(
        agent_id="A4-STATE",
        task_id="T3",
        input_data=vision_output,
        output={"state_path": str(state_path), "state": state},
        reason="assembled GameState from vision output",
    )

    print("Detected cards:")
    for card in cards:
        print(f"slot {card.slot}: {card.name}, confidence={card.confidence:.2f}")
    print(f"\nEstimated elixir: {elixir if elixir is not None else 'unknown'}\n")

    action = RulePolicy().decide(state)
    logger.save_json(logger.actions_dir, "action_0001.json", action)
    logger.write(
        agent_id="A5-POLICY",
        task_id="T4.1",
        input_data=state,
        output=action,
        reason=action.reason,
    )
    execute_dry_run(action, RunMode.ANALYSIS)
    logger.write(
        agent_id="A1-SAFE",
        task_id="T5.3",
        input_data=action,
        output=action,
        reason="dry-run execution only",
    )
    print(f"\nTrace saved:\n{logger.trace_path}")


def run_mock(input_path: Path | None, config: dict[str, Any], logger: TraceLogger) -> None:
    """Run mock mode from an input screenshot or generated state."""
    if input_path is not None:
        frame = load_image(input_path)
        cards = detect_hand_cards(frame, config)
        state = build_game_state(
            source=str(input_path),
            mode=RunMode.MOCK.value,
            hand_cards=cards,
            elixir=estimate_elixir(frame, config),
            in_battle=True,
            low_confidence_threshold=float(config["vision"]["low_confidence_threshold"]),
        )
    else:
        state = generate_mock_state(RunMode.MOCK.value)
    logger.write(
        agent_id="A6-MOCK",
        task_id="T5",
        input_data=str(input_path) if input_path else "generated mock state",
        output=state,
        reason="prepared mock-only state",
    )
    action = RulePolicy().decide(state)
    execute_mock_action(action, RunMode.MOCK)
    canvas_result = MockCanvas().apply_action(action)
    logger.write(
        agent_id="A6-MOCK",
        task_id="T5.1",
        input_data=action,
        output={"action": action, "canvas": canvas_result},
        reason="rendered action result on mock canvas only",
    )
    print(f"Trace saved:\n{logger.trace_path}")


def run_live_disabled(logger: TraceLogger) -> None:
    """Record a safe non-action for live_disabled mode."""
    print(f"Safety: {safety_message(RunMode.LIVE_DISABLED)}")
    logger.write(
        agent_id="A1-SAFE",
        task_id="T0-SAFETY",
        input_data="live_disabled",
        output={"action": "NoOp", "executed": False},
        reason="real game control is disabled by design",
    )
    print(f"Trace saved:\n{logger.trace_path}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="CardVision-Lab MVP pipeline")
    parser.add_argument("--mode", default=None, choices=[mode.value for mode in RunMode])
    parser.add_argument("--input", default=None, help="Offline image path for analysis/mock mode")
    parser.add_argument("--config", default="app/config.yaml", help="YAML config path")
    return parser.parse_args()


def main() -> int:
    """CLI entrypoint."""
    args = parse_args()
    try:
        config = load_config(args.config)
        mode = validate_mode(args.mode or config["run"]["default_mode"])
        logger = TraceLogger()
        if mode == RunMode.LIVE_DISABLED:
            run_live_disabled(logger)
            return 0
        input_path = Path(args.input) if args.input else None
        if mode == RunMode.ANALYSIS:
            if input_path is None:
                raise ValueError("analysis mode requires --input, e.g. samples/frame_001.png")
            run_analysis(input_path, config, logger)
            return 0
        run_mock(input_path, config, logger)
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
