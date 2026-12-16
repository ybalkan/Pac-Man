[← Back to README](../README.md)

# Plan

## Team

**Team Name:** Ragnarok

- Yusuf Balkan (ybalkan)
- Kerem Şener (ksener)

## Responsibilities

- Develop and review the project together.
- Agree on technical decisions and module interfaces.
- Test components before integration.
- Maintain project documentation.
- Ensure both members understand the entire codebase.

## Development Steps

1. **Preparation:** Project structure, dependencies, and environment.
2. **Core System:** Configuration, models, maze, and highscores.
3. **Gameplay:** Game loop, movement, collisions, and scoring.
4. **Ghost AI:** Pathfinding, chasing, fleeing, and respawning.
5. **Progression:** Lives, power-ups, timers, levels, and cheat mode.
6. **User Interface:** Rendering, menus, HUD, and game screens.
7. **Testing:** Integration, debugging, and subject compliance.
8. **Delivery:** Packaging, deployment, and peer review.

## Task Distribution

### Yusuf

**Focus:** Core System & AI

- `src/models/direction.py`
- `src/models/player.py`
- `src/models/ghost.py`
- `src/models/maze.py`
- `src/ai/pathfinding.py`
- `src/io/config.py`
- `src/io/highscore.py`

Responsible for data models, validation, maze representation,
pathfinding, ghost behavior, and data storage.

### Kerem

**Focus:** Gameplay & Rendering

- `src/game/engine.py`
- `src/game/level.py`
- `src/game/collision.py`
- `src/game/score.py`
- `src/rendering/renderer.py`
- `src/rendering/menu.py`
- `src/rendering/hud.py`

Responsible for game mechanics, level progression,
graphical rendering, and user interfaces.

### Shared Tasks

- Development environment and dependencies.
- External maze generator integration.
- Component integration and testing.
- Documentation and code review.
- Packaging, deployment, and peer review.

Tasks may be redistributed according to workload and progress.

## Timeline

**Planned Duration:** 7 days

**Target:** December 15–21, 2026

- **December 15:** Planning, environment, and module interfaces.
- **December 16:** Core models, configuration, and game engine.
- **December 17:** Maze, pathfinding, movement, and collisions.
- **December 18:** Ghost AI, highscores, and game progression.
- **December 19:** User interface, cheat mode, and integration.
- **December 20:** Testing, debugging, and packaging.
- **December 21:** Deployment, final review, and submission.

Testing continues throughout development.
The timeline may change according to project progress.

## Progress

Record the actual completion date and time for each task.

### Preparation

- [x] `13/12/2026 - ??:??` Repository setup.
- [x] `13/12/2026 - ??:??` Subject analysis.
- [x] `14/12/2026 - ??:??` Initial technical research.
- [x] `15/12/2026 - 12:27` Software architecture design.
- [x] `14/12/2026 - 21:32` Project structure creation.
- [x] `15/12/2026 - 15:18` External package added.
- [ ] `--/--/---- - --:--` Project planning.
- [ ] `--/--/---- - --:--` Development environment setup.

### Core System & AI — Yusuf

- [ ] `--/--/---- - --:--` Configuration validation.
- [x] `15/12/2026 - 19:34` Direction model.
- [x] `15/12/2026 - 21:51` Maze model.
- [x] `15/12/2026 - 22:38` Player model.
- [x] `16/12/2026 - 11:20` Ghost model.
- [x] `16/12/2026 - 12:31` BFS pathfinding.
- [x] `16/12/2026 - 13:53` Ghost behavior (chase and flee).
- [ ] `--/--/---- - --:--` Highscore management.

### Gameplay & Rendering — Kerem

- [ ] `--/--/---- - --:--` Game engine.
- [ ] `--/--/---- - --:--` Level management.
- [ ] `--/--/---- - --:--` Collision detection.
- [ ] `--/--/---- - --:--` Scoring system.
- [ ] `--/--/---- - --:--` Graphical rendering.
- [ ] `--/--/---- - --:--` Menus.
- [ ] `--/--/---- - --:--` HUD.
- [ ] `--/--/---- - --:--` Game progression.
- [ ] `--/--/---- - --:--` Cheat mode.

### Integration and Testing — Shared

- [ ] `--/--/---- - --:--` External maze generator integration.
- [ ] `--/--/---- - --:--` Component integration.
- [ ] `--/--/---- - --:--` Complete gameplay testing.
- [ ] `--/--/---- - --:--` Error and edge case testing.
- [ ] `--/--/---- - --:--` Bug fixing.
- [ ] `--/--/---- - --:--` Linting and type checking.
- [ ] `--/--/---- - --:--` Subject compliance verification.

### Packaging and Delivery — Shared

- [ ] `--/--/---- - --:--` Application packaging.
- [ ] `--/--/---- - --:--` Packaged application testing.
- [ ] `--/--/---- - --:--` Itch.io deployment.
- [ ] `--/--/---- - --:--` Documentation completion.
- [ ] `--/--/---- - --:--` Final review.
- [ ] `--/--/---- - --:--` Project submission.

## Work Log

### December 16, 2026 — Yusuf

- **Estimated start:** 09:28
- **End:** 11:20
- **Estimated duration:** 1 hour 52 minutes
- **Module:** `src/models/ghost.py`
- **Work:** Ghost initialization, states, movement, state changes, and respawn.
- **Testing:** All 10 functional checks passed.
- **Code quality:** Flake8 and mypy passed.
- **Status:** Completed.
- **Next task:** BFS pathfinding.

## Risks and Problems

### Potential Risks

- **Maze package:** Test compatibility without modifying the package.
- **Pygame:** Verify MiniLibX function equivalence.
- **Integration:** Agree on module interfaces before development.
- **Ghost AI:** Test pathfinding accuracy and performance.
- **Stability:** Test collisions, timers, and invalid inputs.
- **Packaging:** Verify dependencies and assets in the final build.
- **Delays:** Track progress and redistribute tasks when necessary.

### Problem Log

No active blockers recorded.

Record each problem with its date, description, owner,
status, and solution.