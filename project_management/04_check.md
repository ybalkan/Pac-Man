[← Back to README](../README.md)

# Check

Mark tests as completed only after passing.
Record the actual test date and time.
Document failures in Bugs and Fixes and retest after corrections.

## Requirements Checklist

- [x] `15/12/2026 - 20:13` Python 3.10 or higher.
- [ ] `--/--/---- - --:--` Object-oriented and modular architecture.
- [ ] `--/--/---- - --:--` Graphical functions have MiniLibX equivalents.
- [ ] `--/--/---- - --:--` Assigned maze generator used without modification.
- [ ] `--/--/---- - --:--` Type hints and docstrings.
- [ ] `--/--/---- - --:--` Required Makefile commands work.

## Test Scenarios

### Configuration

- [ ] `--/--/---- - --:--` Game accepts exactly one JSON file argument.
- [ ] `--/--/---- - --:--` Different configuration filenames work.
- [ ] `--/--/---- - --:--` Lines starting with # are ignored.
- [ ] `--/--/---- - --:--` Configuration changes affect gameplay correctly.

### Direction

- [x] `15/12/2026 - 21:34` Direction bitmasks are correct.
- [x] `15/12/2026 - 21:34` Opposite directions are correctly identified.
- [x] `15/12/2026 - 21:34` Coordinate changes are correct for all four directions.

### Maze and Levels

- [x] `15/12/2026 - 19:31` Maze generation works with PERFECT disabled.
- [x] `15/12/2026 - 19:32` Maze generation is reproducible with the same seed.
- [x] `15/12/2026 - 19:33` Tested different seeds produce different mazes.
- [x] `15/12/2026 - 21:51` Maze dimensions are correctly identified.
- [x] `15/12/2026 - 21:51` Maze boundary validation works for tested positions.
- [x] `15/12/2026 - 21:52` Maze cell values are correctly retrieved.
- [x] `15/12/2026 - 21:51` Wall bitmasks are correctly interpreted for the tested cell.
- [x] `15/12/2026 - 21:53` Movement validation works for the tested cell.
- [x] `15/12/2026 - 21:54` Accessible neighboring cells are correctly identified for the tested cell.
- [x] `15/12/2026 - ??:??` Adjacent cell walls are consistent throughout the tested maze.
- [ ] `--/--/---- - --:--` First level uses a fixed seed.
- [ ] `--/--/---- - --:--` Subsequent levels use random seeds.
- [ ] `--/--/---- - --:--` Player spawns at the center.
- [ ] `--/--/---- - --:--` Four ghosts spawn at the corners.
- [ ] `--/--/---- - --:--` Pacgums appear in most corridors.
- [ ] `--/--/---- - --:--` Super-pacgums appear in all four corners.

### Player

- [x] `15/12/2026 - 22:38` Player initialization works.
- [x] `15/12/2026 - 22:38` Player movement works in the tested direction.
- [x] `15/12/2026 - 22:38` Player direction updates after movement.
- [x] `15/12/2026 - 22:38` Movement outside maze boundaries is prevented for tested positions.
- [x] `15/12/2026 - 22:38` Player starts with three lives by default.
- [x] `15/12/2026 - 22:38` Life reduction works.
- [x] `15/12/2026 - 22:38` Player respawns at the initial position.
- [x] `15/12/2026 - 22:38` Movement direction resets after respawn.
- [x] `15/12/2026 - 22:38` Remaining lives are preserved after respawn.
- [x] `15/12/2026 - 22:38` Alive status detection works.
- [x] `15/12/2026 - 22:38` Lives cannot decrease below zero through life reduction.
- [ ] `--/--/---- - --:--` Four-direction movement works.
- [ ] `--/--/---- - --:--` Arrow keys and WASD controls work.
- [ ] `--/--/---- - --:--` Player cannot cross walls or maze boundaries.
- [ ] `--/--/---- - --:--` Normal ghost collision removes one life.
- [ ] `--/--/---- - --:--` Player respawns at the center after losing a life.

### Ghost

- [x] `16/12/2026 - 11:20` Ghost initialization works.
- [x] `16/12/2026 - 11:20` Ghost movement works in the tested direction.
- [x] `16/12/2026 - 11:20` Movement outside maze boundaries is prevented.
- [x] `16/12/2026 - 11:20` Invalid state transitions are prevented.
- [x] `16/12/2026 - 11:20` Eat state transition works.
- [x] `16/12/2026 - 11:20` Normal state transition works.
- [x] `16/12/2026 - 11:20` Eaten state transition works.
- [x] `16/12/2026 - 11:20` Eaten ghosts cannot move.
- [x] `16/12/2026 - 11:20` Eaten state protection works.
- [x] `16/12/2026 - 11:20` Ghost respawn works.

### Pathfinding

- [x] `16/12/2026 - 12:33` BFS finds a valid path.
- [x] `16/12/2026 - 12:33` Path starts at the correct position.
- [x] `16/12/2026 - 12:33` Path ends at the correct position.
- [x] `16/12/2026 - 12:33` Path respects maze walls in the tested maze.
- [x] `16/12/2026 - 12:33` Path contains no repeated positions.
- [x] `16/12/2026 - 12:33` Same start and target are handled.
- [x] `16/12/2026 - 12:33` Invalid start is handled.
- [x] `16/12/2026 - 12:33` Invalid target is handled.
- [x] `16/12/2026 - 12:33` Unreachable target is handled.
- [x] `16/12/2026 - 12:33` BFS finds the shortest path in the test maze.

### Ghost AI

- [x] `16/12/2026 - 12:33` BFS finds valid shortest paths in tested scenarios.
- [ ] `--/--/---- - --:--` Ghosts move autonomously without crossing walls.
- [ ] `--/--/---- - --:--` Normal ghosts chase the player.
- [ ] `--/--/---- - --:--` Edible ghosts flee from the player.
- [ ] `--/--/---- - --:--` Eaten ghosts respawn at their corners after a delay.

### Pacgums and Scoring

- [ ] `--/--/---- - --:--` Collected pacgums disappear.
- [ ] `--/--/---- - --:--` Pacgums award the configured points.
- [ ] `--/--/---- - --:--` Super-pacgums award points and activate power-ups.
- [ ] `--/--/---- - --:--` Eating edible ghosts awards the configured points.
- [ ] `--/--/---- - --:--` Ghosts return to normal after power-up expiration.
- [ ] `--/--/---- - --:--` Score never decreases.

### Game Progression

- [ ] `--/--/---- - --:--` At least 10 playable levels are available.
- [ ] `--/--/---- - --:--` Collecting all pacgums completes the level.
- [ ] `--/--/---- - --:--` Score and lives carry over between levels.
- [ ] `--/--/---- - --:--` Level timer and timeout behavior work.
- [ ] `--/--/---- - --:--` Pause and resume preserve the game state.
- [ ] `--/--/---- - --:--` Losing all lives triggers game over.
- [ ] `--/--/---- - --:--` Completing all levels triggers victory.
- [ ] `--/--/---- - --:--` Cheat mode facilitates gameplay testing.

### User Interface

- [ ] `--/--/---- - --:--` Start Game, View Highscores, Instructions, and Exit work.
- [ ] `--/--/---- - --:--` HUD always displays score, lives, level, and time.
- [ ] `--/--/---- - --:--` Pause menu supports resume and return to main menu.
- [ ] `--/--/---- - --:--` Victory screen displays a congratulatory message.
- [ ] `--/--/---- - --:--` Victory and game-over screens display the final score.
- [ ] `--/--/---- - --:--` Player name input works after victory and defeat.
- [ ] `--/--/---- - --:--` Game returns to the main menu after completion.

### Highscores

- [ ] `--/--/---- - --:--` Scores load at startup and save at game end.
- [ ] `--/--/---- - --:--` Top 10 scores are sorted and displayed with names.
- [ ] `--/--/---- - --:--` Highscores persist after restarting the game.
- [ ] `--/--/---- - --:--` Names allow only letters, numbers, and spaces.
- [ ] `--/--/---- - --:--` Names are limited to 10 characters.
- [ ] `--/--/---- - --:--` Scores accept only non-negative integers.

## Edge Cases

- [ ] `--/--/---- - --:--` Minimum supported maze size works.
- [ ] `--/--/---- - --:--` Simultaneous inputs and rapid direction changes work.
- [x] `16/12/2026 - 12:33` BFS handles unreachable destinations.
- [ ] `--/--/---- - --:--` Simultaneous ghost collisions are handled.
- [ ] `--/--/---- - --:--` Pacgums cannot be collected twice.
- [ ] `--/--/---- - --:--` Multiple super-pacgums are handled consistently.
- [ ] `--/--/---- - --:--` Collisions during power-up expiration are handled.
- [ ] `--/--/---- - --:--` Level completion at the time limit is handled.
- [ ] `--/--/---- - --:--` Repeated pause and resume preserve remaining time.
- [ ] `--/--/---- - --:--` Starting a new game resets the previous game state.
- [ ] `--/--/---- - --:--` Empty highscores, equal scores, and zero scores work.

## Error Handling

### Configuration

- [ ] `--/--/---- - --:--` Missing or extra arguments are handled.
- [ ] `--/--/---- - --:--` Missing files and invalid JSON are handled.
- [ ] `--/--/---- - --:--` Missing or invalid values use safe defaults with warnings.
- [ ] `--/--/---- - --:--` Unknown configuration keys are ignored.

### Maze Generator

- [ ] `--/--/---- - --:--` Generator failures and invalid maze outputs are handled.

### Highscores

- [ ] `--/--/---- - --:--` Missing or corrupted highscore files are handled.
- [ ] `--/--/---- - --:--` Invalid names and scores are handled.
- [ ] `--/--/---- - --:--` File permission errors are handled.

### Application

- [ ] `--/--/---- - --:--` Graphical initialization and asset errors are handled.
- [ ] `--/--/---- - --:--` Errors produce clear messages without tracebacks.
- [ ] `--/--/---- - --:--` Resources are released correctly on exit.

## Code Quality

### Core System & AI

- [x] `15/12/2026 - 21:20` direction.py passes Flake8 and mypy.
- [x] `15/12/2026 - 21:20` maze.py passes Flake8 and mypy.
- [x] `15/12/2026 - 22:40` player.py passes Flake8 and mypy.
- [x] `16/12/2026 - ??:??` ghost.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` pathfinding.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` config.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` highscore.py passes Flake8 and mypy.

### Gameplay & Rendering

- [ ] `--/--/---- - --:--` engine.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` level.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` collision.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` score.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` renderer.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` menu.py passes Flake8 and mypy.
- [ ] `--/--/---- - --:--` hud.py passes Flake8 and mypy.

## Bugs and Fixes

No functional bugs recorded yet.

### BUG-001

- **Date:** 16/12/2026 - 12:28
- **Module:** Pathfinding and package initialization
- **Problem:** Flake8 reported F401 and W292 errors.
- **Expected Result:** All files pass Flake8 and mypy.
- **Cause and Solution:** Removed the unused import and added missing newlines.
- **Responsible:** ybalkan
- **Status:** Fixed, lint verification pending.

### Bug Report Template

- **ID:** BUG-XXX
- **Date:** --/--/---- - --:--
- **Module:**
- **Problem:**
- **Expected Result:**
- **Cause and Solution:**
- **Responsible:**
- **Status:** Open / In Progress / Fixed / Verified

## Final Checklist

- [ ] `--/--/---- - --:--` Flake8 and mypy pass with required flags.
- [ ] `--/--/---- - --:--` All requirements and tests are verified.
- [ ] `--/--/---- - --:--` Identified bugs are resolved and retested.
- [ ] `--/--/---- - --:--` Game works after a clean installation.
- [ ] `--/--/---- - --:--` Root packaging script works correctly.
- [ ] `--/--/---- - --:--` Packaged game is fully functional.
- [ ] `--/--/---- - --:--` In-package instructions are included.
- [ ] `--/--/---- - --:--` Free, unlisted or private Itch.io build is available.
- [ ] `--/--/---- - --:--` README and project management documents are complete.
- [ ] `--/--/---- - --:--` Unnecessary files and debug code are removed.
- [ ] `--/--/---- - --:--` Required files are committed and pushed.
- [ ] `--/--/---- - --:--` Both members can explain and modify the code.