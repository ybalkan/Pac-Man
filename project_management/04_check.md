# Check

Tests must be marked as completed only after passing.
Record the actual test date and time.
Document failed tests in Bugs and Fixes and retest
after applying corrections.

## Requirements Checklist

### Technical Requirements

- [ ] `--/--/---- - --:--` Python 3.10 or higher.
- [ ] `--/--/---- - --:--` Object-oriented and modular architecture.
- [ ] `--/--/---- - --:--` Compatible graphical library.
- [ ] `--/--/---- - --:--` JSON configuration support.
- [ ] `--/--/---- - --:--` Assigned maze generator used without modification.
- [ ] `--/--/---- - --:--` Persistent highscore system.
- [ ] `--/--/---- - --:--` Required Makefile commands.
- [ ] `--/--/---- - --:--` Type hints and docstrings.

### Game Requirements

- [ ] `--/--/---- - --:--` Playable Pac-Man game.
- [ ] `--/--/---- - --:--` Four autonomous ghosts.
- [ ] `--/--/---- - --:--` Pacgums and super-pacgums.
- [ ] `--/--/---- - --:--` Lives and scoring system.
- [ ] `--/--/---- - --:--` At least 10 playable levels.
- [ ] `--/--/---- - --:--` Level time limits.
- [ ] `--/--/---- - --:--` Pause and resume.
- [ ] `--/--/---- - --:--` Functional cheat mode.
- [ ] `--/--/---- - --:--` Complete graphical user interface.
- [ ] `--/--/---- - --:--` Victory and defeat conditions.

### Delivery Requirements

- [ ] `--/--/---- - --:--` Flake8 and mypy checks passed.
- [ ] `--/--/---- - --:--` Graceful error handling.
- [ ] `--/--/---- - --:--` Functional packaged application.
- [ ] `--/--/---- - --:--` Public platform deployment.
- [ ] `--/--/---- - --:--` Complete README.
- [ ] `--/--/---- - --:--` Project management documentation.


## Test Scenarios

### Maze and Levels

- [ ] `--/--/---- - --:--` Maze generation works with PERFECT disabled.
- [ ] `--/--/---- - --:--` First level uses a fixed seed.
- [ ] `--/--/---- - --:--` Subsequent levels use random seeds.
- [ ] `--/--/---- - --:--` Player spawns at the center.
- [ ] `--/--/---- - --:--` Four ghosts spawn at the corners.
- [ ] `--/--/---- - --:--` Pacgums and super-pacgums are placed correctly.

### Player

- [ ] `--/--/---- - --:--` Arrow keys and WASD controls work.
- [ ] `--/--/---- - --:--` Player cannot move through walls.
- [ ] `--/--/---- - --:--` Ghost collision removes one life.
- [ ] `--/--/---- - --:--` Player respawns after losing a life.

### Ghost AI

- [ ] `--/--/---- - --:--` BFS finds valid shortest paths.
- [ ] `--/--/---- - --:--` Ghosts move autonomously.
- [ ] `--/--/---- - --:--` Ghosts respect maze walls.
- [ ] `--/--/---- - --:--` Ghosts chase the player normally.
- [ ] `--/--/---- - --:--` Edible ghosts flee from the player.
- [ ] `--/--/---- - --:--` Eaten ghosts respawn after a delay.

### Pacgums and Scoring

- [ ] `--/--/---- - --:--` Collected pacgums disappear.
- [ ] `--/--/---- - --:--` Pacgums increase the score.
- [ ] `--/--/---- - --:--` Super-pacgums activate temporary power-ups.
- [ ] `--/--/---- - --:--` Eating an edible ghost increases the score.
- [ ] `--/--/---- - --:--` Score never decreases.

### Game Progression

- [ ] `--/--/---- - --:--` Collecting all pacgums completes the level.
- [ ] `--/--/---- - --:--` Score and lives carry over between levels.
- [ ] `--/--/---- - --:--` Level timer works correctly.
- [ ] `--/--/---- - --:--` Pause and resume work correctly.
- [ ] `--/--/---- - --:--` Losing all lives triggers game over.
- [ ] `--/--/---- - --:--` Completing all levels triggers victory.
- [ ] `--/--/---- - --:--` Cheat mode functions correctly.

### User Interface

- [ ] `--/--/---- - --:--` Main menu options work correctly.
- [ ] `--/--/---- - --:--` HUD displays score, lives, level, and time.
- [ ] `--/--/---- - --:--` Instructions and highscores are accessible.
- [ ] `--/--/---- - --:--` Victory and game-over screens display correctly.
- [ ] `--/--/---- - --:--` Player name input works correctly.
- [ ] `--/--/---- - --:--` Returning to the main menu works correctly.

### Highscores

- [ ] `--/--/---- - --:--` Final score is saved correctly.
- [ ] `--/--/---- - --:--` Highscores are sorted in descending order.
- [ ] `--/--/---- - --:--` Only the top 10 scores are retained.
- [ ] `--/--/---- - --:--` Highscores persist after restarting the game.

## Edge Cases

### Maze and Movement

- [ ] `--/--/---- - --:--` Minimum supported maze size works.
- [ ] `--/--/---- - --:--` Player cannot move outside maze boundaries.
- [ ] `--/--/---- - --:--` Simultaneous movement inputs are handled correctly.
- [ ] `--/--/---- - --:--` Rapid direction changes work correctly.
- [ ] `--/--/---- - --:--` BFS handles unreachable destinations.

### Gameplay

- [ ] `--/--/---- - --:--` Simultaneous ghost collisions are handled correctly.
- [ ] `--/--/---- - --:--` A pacgum cannot be collected twice.
- [ ] `--/--/---- - --:--` Multiple super-pacgums are handled correctly.
- [ ] `--/--/---- - --:--` Power-up expiration works during ghost collisions.
- [ ] `--/--/---- - --:--` Level completion at the time limit is handled correctly.
- [ ] `--/--/---- - --:--` Repeated pause and resume do not affect timers.
- [ ] `--/--/---- - --:--` Starting a new game resets the previous game state.

### Highscores

- [ ] `--/--/---- - --:--` Empty highscore list is handled correctly.
- [ ] `--/--/---- - --:--` Equal scores are handled consistently.
- [ ] `--/--/---- - --:--` Zero score is accepted.
- [ ] `--/--/---- - --:--` Player name length limit is enforced.

## Error Handling

### Configuration

- [ ] `--/--/---- - --:--` Missing command-line argument is handled.
- [ ] `--/--/---- - --:--` Extra command-line arguments are rejected.
- [ ] `--/--/---- - --:--` Missing configuration file is handled.
- [ ] `--/--/---- - --:--` Invalid JSON syntax is handled.
- [ ] `--/--/---- - --:--` Configuration comments are supported.
- [ ] `--/--/---- - --:--` Missing values use safe defaults.
- [ ] `--/--/---- - --:--` Invalid values are corrected or replaced.
- [ ] `--/--/---- - --:--` Unknown configuration keys are ignored.

### Maze Generator

- [ ] `--/--/---- - --:--` Maze generation failure is handled.
- [ ] `--/--/---- - --:--` Invalid maze output is handled.

### Highscores

- [ ] `--/--/---- - --:--` Missing highscore file is handled.
- [ ] `--/--/---- - --:--` Corrupted highscore file is handled.
- [ ] `--/--/---- - --:--` Invalid names and scores are handled.
- [ ] `--/--/---- - --:--` File permission errors are handled.

### Application

- [ ] `--/--/---- - --:--` Graphical initialization failure is handled.
- [ ] `--/--/---- - --:--` Missing assets are handled.
- [ ] `--/--/---- - --:--` Error messages are clear and informative.
- [ ] `--/--/---- - --:--` No unhandled exceptions or tracebacks occur.
- [ ] `--/--/---- - --:--` Resources are released correctly on exit.

## Bugs and Fixes

No bugs recorded yet.

### Bug Report Template

- **ID:** BUG-001
- **Date:** --/--/---- - --:--
- **Module:**
- **Description:**
- **Expected Behavior:**
- **Actual Behavior:**
- **Cause:**
- **Solution:**
- **Responsible:**
- **Status:** Open / In Progress / Fixed / Verified

## Final Checklist

### Code Quality

- [ ] `--/--/---- - --:--` Flake8 passes without errors.
- [ ] `--/--/---- - --:--` Mypy passes with required flags.
- [ ] `--/--/---- - --:--` All required Makefile commands work.
- [ ] `--/--/---- - --:--` Unnecessary files and debug code are removed.

### Validation

- [ ] `--/--/---- - --:--` All mandatory requirements are satisfied.
- [ ] `--/--/---- - --:--` All test scenarios pass.
- [ ] `--/--/---- - --:--` All identified bugs are resolved and verified.
- [ ] `--/--/---- - --:--` Game works after a clean installation.

### Packaging and Deployment

- [ ] `--/--/---- - --:--` Packaging script works correctly.
- [ ] `--/--/---- - --:--` Packaged game is fully functional.
- [ ] `--/--/---- - --:--` In-package instructions are included.
- [ ] `--/--/---- - --:--` Game is available on Itch.io as a free,
  unlisted or private build.

### Documentation and Submission

- [ ] `--/--/---- - --:--` README contains all required sections.
- [ ] `--/--/---- - --:--` Project management documents are updated.
- [ ] `--/--/---- - --:--` Repository contains all required files.
- [ ] `--/--/---- - --:--` Repository is synchronized with the remote.
- [ ] `--/--/---- - --:--` Both members can explain and modify the code.
- [ ] `--/--/---- - --:--` Project is ready for peer review.