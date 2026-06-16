# CardVision-Lab

CardVision-Lab is a Python technical practice framework for computer vision,
state modeling, policy suggestion, trace logging, and mock simulation.

This project is for computer vision, state modeling, policy suggestion, and
mock simulation only. It does not automate real Clash Royale gameplay.

## What It Is

- Offline screenshot or video-frame analysis.
- Hand-card, elixir-bar, and arena-region recognition experiments.
- GameState construction from vision results.
- Safe strategy suggestion through dry-run Action objects.
- Mock-only action visualization in a self-contained test surface.
- JSONL trace logging for replay and audit.

## What It Is Not

CardVision-Lab is not a real-game automation bot. It does not implement real
Clash Royale auto-farming, automatic card deployment, or real game window
clicking. Real game automation is intentionally outside the project boundary.

## Why No Real Game Auto-Clicking

The project is designed for compliant engineering practice: vision pipelines,
state modeling, explainable policy suggestions, and mock demonstrations. Real
game automation can violate platform rules and creates unsafe behavior, so the
code only supports `analysis`, `mock`, and non-operational `live_disabled`.

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e ".[dev]"
```

## Run Analysis

```bash
python3 app/main.py --mode analysis --input samples/frame_001.png --config app/config.yaml
```

If the sample image does not exist, the command prints a clear error. When the
image exists, the pipeline detects four hand slots, estimates elixir, builds a
GameState, prints a dry-run Action, and writes trace logs.

## Run Mock

```bash
python3 app/main.py --mode mock --config app/config.yaml
```

Mock mode uses a generated GameState unless `--input` is provided. It only
updates the built-in mock canvas and never controls real windows.

## View Trace

Each run creates:

```text
logs/run_YYYY_MM_DD_HHMMSS/
├── trace.jsonl
├── frames/
├── states/
└── actions/
```

Open `trace.jsonl` to inspect capture, vision, state, policy, and action
records.

## Project Structure

```text
app/          CLI, config, modes, trace logger
capture/      image/video readers, calibration, safe window stub
vision/       hand card detector, template matcher, elixir detector
state/        Card, GameState, coordinate helpers
policy/       rule and random policies
action/       Action schema, dry-run, mock-only executor
mock_game/    built-in safe mock surface
assets/       local card templates
samples/      offline sample inputs
tests/        pytest coverage
docs/         architecture, safety, agents, trace, task tree
```

## Roadmap

- Add richer offline sample fixtures.
- Improve template matching and confidence calibration.
- Add video replay tooling.
- Expand mock_game visualization.
- Add CI for linting and tests.
