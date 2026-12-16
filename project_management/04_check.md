[← Back to README](../README.md)

# Check

Record the date and time of completed tests.
Fix and retest any failed checks.

## Requirements

- [x] `15/12/2026 - 20:13` Python 3.10 or higher.
- [ ] `--/--/---- - --:--` Object-oriented and modular structure.
- [ ] `--/--/---- - --:--` MiniLibX-compatible graphical functions.
- [ ] `--/--/---- - --:--` External maze generator used without changes.
- [ ] `--/--/---- - --:--` Type hints and docstrings.
- [ ] `--/--/---- - --:--` Required Makefile commands.

## Tests

### Configuration

- [ ] `--/--/---- - --:--` JSON file argument and filename validation.
- [ ] `--/--/---- - --:--` Comment support and configuration loading.
- [ ] `--/--/---- - --:--` Default values and unknown keys.
- [ ] `--/--/---- - --:--` Configuration changes affect the game.

### Direction

- [x] `15/12/2026 - 21:34` Bitmasks, opposite directions and coordinate changes.

### Maze

- [x] `15/12/2026 - 19:31` Generation with PERFECT disabled.
- [x] `15/12/2026 - 19:33` Fixed and different seed tests.
- [x] `15/12/2026 - 21:52` Dimensions, boundaries and cell values.
- [x] `15/12/2026 - 21:54` Wall, movement and neighbor checks.
- [x] `15/12/2026 - ??:??` Adjacent wall consistency.
- [ ] `--/--/---- - --:--` Fixed seed for the first level.
- [ ] `--/--/---- - --:--` Random seeds for the next levels.
- [ ] `--/--/---- - --:--` Player and ghost spawn positions.
- [ ] `--/--/---- - --:--` Pacgum and super-pacgum placement.

### Player

- [x] `15/12/2026 - 22:38` Initialization and default lives.
- [x] `15/12/2026 - 22:38` Movement, direction and boundary checks.
- [x] `15/12/2026 - 22:38` Life reduction and alive status.
- [x] `15/12/2026 - 22:38` Respawn and state reset.
- [ ] `--/--/---- - --:--` Four-direction movement and wall protection.
- [ ] `--/--/---- - --:--` Arrow keys and WASD controls.
- [ ] `--/--/---- - --:--` Ghost collision and center respawn.

### Ghost

- [x] `16/12/2026 - 11:20` Initialization and movement.
- [x] `16/12/2026 - 11:20` Boundary checks.
- [x] `16/12/2026 - 11:20` NORMAL, EAT and EATEN states.
- [x] `16/12/2026 - 11:20` Invalid state and movement protection.
- [x] `16/12/2026 - 11:20` Respawn.

### Ghost AI

### Ghost AI

- [x] `16/12/2026 - 12:31` BFS pathfinding and shortest path.
- [x] `16/12/2026 - 12:31` Path validity and unreachable targets.
- [x] `16/12/2026 - 13:27` Chase direction in all four directions.
- [x] `16/12/2026 - 13:27` Invalid and equal positions.
- [x] `16/12/2026 - 13:27` Chase simulation in generated maze.
- [x] `16/12/2026 - 13:52` Flee direction in all four directions.
- [x] `16/12/2026 - 13:52` Invalid positions and blocked movement.
- [x] `16/12/2026 - 13:52` Best escape direction.
- [ ] `--/--/---- - --:--` Autonomous ghost movement.
- [ ] `--/--/---- - --:--` Chase and flee during gameplay.
- [ ] `--/--/---- - --:--` Delayed ghost respawn.

### Pacgums and Scoring

- [ ] `--/--/---- - --:--` Pacgum collection and removal.
- [ ] `--/--/---- - --:--` Pacgum and super-pacgum points.
- [ ] `--/--/---- - --:--` Power-up activation and expiration.
- [ ] `--/--/---- - --:--` Ghost points and score updates.
- [ ] `--/--/---- - --:--` Score never decreases.

### Game Progression

- [ ] `--/--/---- - --:--` At least 10 playable levels.
- [ ] `--/--/---- - --:--` Level completion and transition.
- [ ] `--/--/---- - --:--` Score and lives between levels.
- [ ] `--/--/---- - --:--` Level timer and timeout.
- [ ] `--/--/---- - --:--` Pause and resume.
- [ ] `--/--/---- - --:--` Game over and victory.
- [ ] `--/--/---- - --:--` Cheat mode.

### User Interface

- [ ] `--/--/---- - --:--` Main menu and navigation.
- [ ] `--/--/---- - --:--` Instructions and highscores.
- [ ] `--/--/---- - --:--` HUD: score, lives, level and time.
- [ ] `--/--/---- - --:--` Pause menu.
- [ ] `--/--/---- - --:--` Victory and game-over screens.
- [ ] `--/--/---- - --:--` Final score and player name input.
- [ ] `--/--/---- - --:--` Return to main menu.

### Highscores

- [ ] `--/--/---- - --:--` Loading and saving scores.
- [ ] `--/--/---- - --:--` Top 10 sorting and display.
- [ ] `--/--/---- - --:--` Score persistence.
- [ ] `--/--/---- - --:--` Name validation and 10-character limit.
- [ ] `--/--/---- - --:--` Non-negative integer scores.

## Edge Cases

- [x] `16/12/2026 - 12:31` Unreachable BFS targets.
- [x] `16/12/2026 - 13:27` Unreachable chase targets.
- [ ] `--/--/---- - --:--` Minimum maze size.
- [ ] `--/--/---- - --:--` Rapid and simultaneous inputs.
- [ ] `--/--/---- - --:--` Multiple ghost collisions.
- [ ] `--/--/---- - --:--` Repeated pacgum collection.
- [ ] `--/--/---- - --:--` Multiple power-ups and expiration.
- [ ] `--/--/---- - --:--` Level completion at timeout.
- [ ] `--/--/---- - --:--` Repeated pause and resume.
- [ ] `--/--/---- - --:--` New game state reset.
- [ ] `--/--/---- - --:--` Empty, equal and zero highscores.

## Error Handling

- [ ] `--/--/---- - --:--` Missing or extra arguments.
- [ ] `--/--/---- - --:--` Missing files and invalid JSON.
- [ ] `--/--/---- - --:--` Invalid configuration values.
- [ ] `--/--/---- - --:--` Maze generator failures and invalid outputs.
- [ ] `--/--/---- - --:--` Missing or corrupted highscore files.
- [ ] `--/--/---- - --:--` Invalid names and scores.
- [ ] `--/--/---- - --:--` File permission errors.
- [ ] `--/--/---- - --:--` Graphics and asset errors.
- [ ] `--/--/---- - --:--` Clear error messages without tracebacks.
- [ ] `--/--/---- - --:--` Resource cleanup.

## Code Quality

Flake8 and mypy checks.

### Core System & AI

- [x] `15/12/2026 - 21:20` direction.py
- [x] `15/12/2026 - 21:20` maze.py
- [x] `15/12/2026 - 22:40` player.py
- [x] `16/12/2026 - 13:27` ghost.py
- [x] `16/12/2026 - 13:27` pathfinding.py
- [ ] `--/--/---- - --:--` config.py
- [ ] `--/--/---- - --:--` highscore.py

### Gameplay & Rendering

- [ ] `--/--/---- - --:--` engine.py
- [ ] `--/--/---- - --:--` level.py
- [ ] `--/--/---- - --:--` collision.py
- [ ] `--/--/---- - --:--` score.py
- [ ] `--/--/---- - --:--` renderer.py
- [ ] `--/--/---- - --:--` menu.py
- [ ] `--/--/---- - --:--` hud.py

## Bugs and Fixes

### BUG-001

- **Date:** 16/12/2026 - 12:28
- **Module:** Pathfinding and package initialization.
- **Problem:** F401 and W292 lint errors.
- **Fix:** Removed unused import and added missing newlines.
- **Responsible:** ybalkan
- **Status:** Verified (16/12/2026 - 13:27).

## Final Checklist

- [ ] `--/--/---- - --:--` All requirements and tests completed.
- [ ] `--/--/---- - --:--` All bugs fixed and retested.
- [ ] `--/--/---- - --:--` Final Flake8 and mypy checks.
- [ ] `--/--/---- - --:--` Clean installation and game launch.
- [ ] `--/--/---- - --:--` Packaging script and packaged game.
- [ ] `--/--/---- - --:--` In-package instructions.
- [ ] `--/--/---- - --:--` Free and unlisted/private Itch.io release.
- [ ] `--/--/---- - --:--` README and project management documents.
- [ ] `--/--/---- - --:--` Unnecessary files removed.
- [ ] `--/--/---- - --:--` All required files committed and pushed.
- [ ] `--/--/---- - --:--` Both members ready for peer review.