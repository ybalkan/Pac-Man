[← Back to README](../README.md)

# Plan

## Team — Ragnarok

- Yusuf Balkan (ybalkan)
- Kerem Şener (ksener)

Both members develop, test, review, and maintain the project.

## Task Distribution

### Yusuf — Core System & AI

- `src/models/direction.py`
- `src/models/maze.py`
- `src/models/player.py`
- `src/models/ghost.py`
- `src/ai/pathfinding.py`
- `src/io/config.py`
- `src/io/highscore.py`

### Kerem — Gameplay & Rendering

- `src/game/engine.py`
- `src/game/level.py`
- `src/game/collision.py`
- `src/game/score.py`
- `src/rendering/renderer.py`
- `src/rendering/menu.py`
- `src/rendering/hud.py`

### Shared

- Integration and testing.
- Documentation and code review.
- Packaging and deployment.
- Final review and submission.

## Timeline

**Duration:** 7 days (December 15–21, 2026)

- **15 Dec:** Planning and environment.
- **16 Dec:** Core models, configuration, and engine.
- **17 Dec:** Maze, pathfinding, movement, and collisions.
- **18 Dec:** Ghost AI, highscores, and progression.
- **19 Dec:** UI, cheat mode, and integration.
- **20 Dec:** Testing and packaging.
- **21 Dec:** Deployment and submission.

## Progress

### Preparation

- [x] `13/12/2026 - ??:??` Repository setup.
- [x] `13/12/2026 - ??:??` Subject analysis.
- [x] `14/12/2026 - ??:??` Technical research.
- [x] `15/12/2026 - 12:27` Architecture design.
- [x] `14/12/2026 - 21:32` Project structure.
- [x] `15/12/2026 - 15:18` External package.
- [ ] `--/--/---- - --:--` Project planning.
- [ ] `--/--/---- - --:--` Environment setup.

### Core System & AI — Yusuf

- [x] `15/12/2026 - 19:34` Direction model.
- [x] `15/12/2026 - 21:51` Maze model.
- [x] `15/12/2026 - 22:38` Player model.
- [x] `16/12/2026 - 11:20` Ghost model.
- [x] `16/12/2026 - 12:31` BFS pathfinding.
- [x] `16/12/2026 - 13:53` Chase and flee.
- [x] `16/12/2026 - 15:47` Configuration validation.
- [ ] `--/--/---- - --:--` Highscore management.

### Gameplay & Rendering — Kerem

- [ ] `--/--/---- - --:--` Game engine.
- [ ] `--/--/---- - --:--` Level management.
- [ ] `--/--/---- - --:--` Collision detection.
- [ ] `--/--/---- - --:--` Scoring system.
- [ ] `--/--/---- - --:--` Rendering.
- [ ] `--/--/---- - --:--` Menus.
- [ ] `--/--/---- - --:--` HUD.
- [ ] `--/--/---- - --:--` Game progression.
- [ ] `--/--/---- - --:--` Cheat mode.

### Integration & Testing — Shared

- [ ] `--/--/---- - --:--` Maze generator integration.
- [ ] `--/--/---- - --:--` Component integration.
- [ ] `--/--/---- - --:--` Gameplay testing.
- [ ] `--/--/---- - --:--` Error and edge case testing.
- [ ] `--/--/---- - --:--` Bug fixing.
- [ ] `--/--/---- - --:--` Lint and type checks.
- [ ] `--/--/---- - --:--` Subject compliance.

### Delivery — Shared

- [ ] `--/--/---- - --:--` Packaging.
- [ ] `--/--/---- - --:--` Package testing.
- [ ] `--/--/---- - --:--` Itch.io deployment.
- [ ] `--/--/---- - --:--` Documentation.
- [ ] `--/--/---- - --:--` Final review.
- [ ] `--/--/---- - --:--` Submission.

## Work Log

### December 16 — Yusuf

- `09:28 (estimated) – 11:20` Ghost model — 10/10 tests.
- `12:31` BFS — 10/10 tests.
- `13:27` Chase — 10/10 tests.
- `13:53` Flee completed — 10/10 tests.
- `15:47` Configuration — 14/14 tests.

All completed modules passed Flake8 and mypy.

## Risks

- External maze generator compatibility.
- Pygame and MiniLibX equivalence.
- Module integration.
- Game stability and performance.
- Packaging and deployment.
- Development delays.

## Problem Log

No active blockers recorded.