# Architecture

CardVision-Lab follows a layered offline-analysis architecture:

```text
Screen / Video Input
↓
Capture Layer
↓
Vision Layer
↓
State Layer
↓
Policy Layer
↓
Action Layer
↓
Logger / Replay / Trace
```

## Capture Layer

`capture/` loads offline screenshots and video frames. Coordinates are expressed
as normalized values and converted to pixels through calibration helpers. The
window capture module is a safety stub and does not target real games.

## Vision Layer

`vision/` crops configured regions, splits the hand area into four slots,
matches templates from `assets/card_templates/`, estimates elixir, and returns
structured confidence values. Missing templates return `unknown` gracefully.

## State Layer

`state/` defines `Card` and `GameState`. The state builder combines vision
outputs, computes average confidence, and marks uncertain states when confidence
falls below the configured threshold.

## Policy Layer

`policy/` consumes GameState and emits explainable Action suggestions. The MVP
RulePolicy returns NoOp, Wait, or DropCard suggestions only.

## Action Layer

`action/` defines JSON-serializable actions and safe executors. Analysis mode is
dry-run only. Mock mode is limited to the built-in mock surface.
`live_disabled` records a NoOp and performs no operation.

## Trace Layer

`app/logger.py` creates per-run directories and appends JSONL trace entries for
capture, vision, state, policy, and action steps.
