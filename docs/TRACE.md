# Trace

Every run creates a directory under `logs/`:

```text
logs/run_YYYY_MM_DD_HHMMSS/
├── trace.jsonl
├── frames/
├── states/
└── actions/
```

## JSONL Entry

Each line in `trace.jsonl` follows this shape:

```json
{
  "run_id": "run_YYYY_MM_DD_HHMMSS",
  "step_id": "STEP-0001",
  "agent_id": "A2-VISION",
  "task_id": "T2",
  "input": "frames/frame_001.png",
  "output": {},
  "reason": "detected hand slots",
  "timestamp": "2026-01-01T00:00:00+00:00"
}
```

## Covered Steps

- Capture result and saved frame path.
- Vision result with cards, confidence, elixir, and arena metadata.
- GameState artifact path and JSON-safe payload.
- Policy Action and reason.
- Action-layer execution result.

## Replay Design

The first replay tool should read `trace.jsonl`, locate saved frame/state/action
artifacts, and print or render each step in order. Replay must remain offline and
must not execute real game actions.
