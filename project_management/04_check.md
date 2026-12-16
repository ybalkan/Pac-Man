[← Back to README](../README.md)

# Check

Record completed tests with their date and time.

## Requirements

- [x] `15/12/2026 - 20:13` Python 3.10+.
- [ ] `--/--/---- - --:--` OOP and modular structure.
- [ ] `--/--/---- - --:--` MiniLibX compatibility.
- [ ] `--/--/---- - --:--` Unmodified external maze generator.
- [ ] `--/--/---- - --:--` Type hints and docstrings.
- [ ] `--/--/---- - --:--` Required Makefile commands.

## Tests

### Configuration

- [x] `16/12/2026 - 15:47` JSON loading and comment support.
- [x] `16/12/2026 - 15:47` Defaults and unknown keys.
- [x] `16/12/2026 - 15:52` Missing and invalid values.
- [x] `16/12/2026 - 15:52` Level validation.
- [x] `16/12/2026 - 15:47` File and JSON error handling.
- [ ] `--/--/---- - --:--` CLI argument validation.
- [ ] `--/--/---- - --:--` Configuration changes during gameplay.

### Direction

- [x] `15/12/2026 - 21:34` Bitmasks, opposites and coordinates.

### Maze

- [x] `15/12/2026 - 19:31` PERFECT disabled.
- [x] `15/12/2026 - 19:33` Fixed and different seeds.
- [x] `15/12/2026 - 21:52` Dimensions, boundaries and cells.
- [x] `15/12/2026 - 21:54` Walls, movement and neighbors.
- [x] `15/12/2026 - ??:??` Adjacent wall consistency.
- [ ] `--/--/---- - --:--` Fixed first level and random next levels.
- [ ] `--/--/---- - --:--` Player and ghost spawn positions.
- [ ] `--/--/---- - --:--` Pacgum placement.

### Player

- [x] `15/12/2026 - 22:38` Initialization and lives.
- [x] `15/12/2026 - 22:38` Movement and boundaries.
- [x] `15/12/2026 - 22:38` Life reduction and alive status.
- [x] `15/12/2026 - 22:38` Respawn and state reset.
- [ ] `--/--/---- - --:--` Four-direction movement and wall protection.
- [ ] `--/--/---- - --:--` Keyboard controls.
- [ ] `--/--/---- - --:--` Ghost collision and center respawn.

### Ghost

- [x] `16/12/2026 - 11:20` Initialization, movement and boundaries.
- [x] `16/12/2026 - 11:20` NORMAL, EAT and EATEN states.
- [x] `16/12/2026 - 11:20` State and movement protection.
- [x] `16/12/2026 - 11:20` Respawn.

### Ghost AI

- [x] `16/12/2026 - 12:31` BFS, shortest path and unreachable targets.
- [x] `16/12/2026 - 13:27` Chase directions and invalid positions.
- [x] `16/12/2026 - 13:27` Chase simulation.
- [x] `16/12/2026 - 13:52` Flee directions and blocked movement.
- [x] `16/12/2026 - 13:52` Invalid positions and best escape direction.
- [ ] `--/--/---- - --:--` Autonomous chase and flee.
- [ ] `--/--/---- - --:--` Delayed respawn.

### Pacgums and Scoring

- [ ] `--/--/---- - --:--` Pacgum collection and removal.
- [ ] `--/--/---- - --:--` Pacgum, super-pacgum and ghost points.
- [ ] `--/--/---- - --:--` Power-up activation and expiration.
- [ ] `--/--/---- - --:--` Score updates without reduction.

### Game Progression

- [ ] `--/--/---- - --:--` At least 10 playable levels.
- [ ] `--/--/---- - --:--` Level transitions.
- [ ] `--/--/---- - --:--` Score and lives between levels.
- [ ] `--/--/---- - --:--` Timer and timeout.
- [ ] `--/--/---- - --:--` Pause and resume.
- [ ] `--/--/---- - --:--` Game over and victory.
- [ ] `--/--/---- - --:--` Cheat mode.

### User Interface

- [ ] `--/--/---- - --:--` Main menu and navigation.
- [ ] `--/--/---- - --:--` Instructions and highscores.
- [ ] `--/--/---- - --:--` HUD: score, lives, level and time.
- [ ] `--/--/---- - --:--` Pause, victory and game-over screens.
- [ ] `--/--/---- - --:--` Final score and name input.
- [ ] `--/--/---- - --:--` Return to main menu.

### Highscores

- [ ] `--/--/---- - --:--` Loading, saving and persistence.
- [ ] `--/--/---- - --:--` Top 10 sorting and display.
- [ ] `--/--/---- - --:--` Name validation and character limit.
- [ ] `--/--/---- - --:--` Non-negative integer scores.

## Edge Cases

- [x] `16/12/2026 - 12:31` Unreachable BFS targets.
- [x] `16/12/2026 - 13:27` Unreachable chase targets.
- [ ] `--/--/---- - --:--` Minimum maze size.
- [ ] `--/--/---- - --:--` Rapid and simultaneous inputs.
- [ ] `--/--/---- - --:--` Multiple ghost collisions.
- [ ] `--/--/---- - --:--` Repeated pacgum and power-up collection.
- [ ] `--/--/---- - --:--` Level completion at timeout.
- [ ] `--/--/---- - --:--` Repeated pause and resume.
- [ ] `--/--/---- - --:--` New game reset.
- [ ] `--/--/---- - --:--` Empty, equal and zero highscores.

## Error Handling

- [x] `16/12/2026 - 15:47` Missing configuration files and invalid JSON.
- [x] `16/12/2026 - 15:47` Invalid configuration values.
- [ ] `--/--/---- - --:--` Missing or extra arguments.
- [ ] `--/--/---- - --:--` Maze generator failures.
- [ ] `--/--/---- - --:--` Missing or corrupted highscore files.
- [ ] `--/--/---- - --:--` Invalid names and scores.
- [ ] `--/--/---- - --:--` File permission errors.
- [ ] `--/--/---- - --:--` Graphics and asset errors.
- [ ] `--/--/---- - --:--` No tracebacks and resource cleanup.

## Code Quality

Flake8 and mypy.

### Yusuf

- [x] `15/12/2026 - 21:20` direction.py
- [x] `15/12/2026 - 21:20` maze.py
- [x] `15/12/2026 - 22:40` player.py
- [x] `16/12/2026 - 13:27` ghost.py
- [x] `16/12/2026 - 13:27` pathfinding.py
- [x] `16/12/2026 - ??:??` config.py
- [ ] `--/--/---- - --:--` highscore.py

### Kerem

- [ ] `--/--/---- - --:--` engine.py
- [ ] `--/--/---- - --:--` level.py
- [ ] `--/--/---- - --:--` collision.py
- [ ] `--/--/---- - --:--` score.py
- [ ] `--/--/---- - --:--` renderer.py
- [ ] `--/--/---- - --:--` menu.py
- [ ] `--/--/---- - --:--` hud.py

## Bugs and Fixes

### BUG-001 — ybalkan

- **Date:** 16/12/2026 - 12:28
- **Problem:** F401 and W292 lint errors.
- **Fix:** Removed unused import and added missing newlines.
- **Status:** Verified (16/12/2026 - 13:27).

## Final Checklist

- [ ] `--/--/---- - --:--` All requirements and tests completed.
- [ ] `--/--/---- - --:--` All bugs fixed and retested.
- [ ] `--/--/---- - --:--` Final lint checks.
- [ ] `--/--/---- - --:--` Clean installation and launch.
- [ ] `--/--/---- - --:--` Packaging script and packaged game.
- [ ] `--/--/---- - --:--` In-package instructions.
- [ ] `--/--/---- - --:--` Free and unlisted/private Itch.io release.
- [ ] `--/--/---- - --:--` Documentation completed.
- [ ] `--/--/---- - --:--` Repository cleaned, committed and pushed.
- [ ] `--/--/---- - --:--` Both members ready for peer review.