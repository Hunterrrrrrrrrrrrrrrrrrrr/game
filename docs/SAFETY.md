# Safety

CardVision-Lab is limited to computer vision, state modeling, policy suggestion,
dry-run output, and mock simulation.

## Explicitly Prohibited

- Real Clash Royale auto-farming.
- Real match automation.
- Real game window clicking.
- Real game card deployment.
- Bypassing game rules or platform controls.

## Allowed Modes

- `analysis`: reads offline input, prints suggestions, executes no click.
- `mock`: runs only against the built-in `mock_game` surface.
- `live_disabled`: preserved as a visible boundary; it only prints a safety
  message and writes a NoOp trace.

## Code-Level Guardrails

- `run.allow_live_game_control` must be `false`.
- `action/dry_run.py` never clicks.
- `action/mock_mouse.py` only marks mock actions as executed in `mock` mode.
- `capture/window_capture.py` is a NotImplemented safety stub.

Any future contribution that introduces real game automation is out of scope and
must be rejected.
