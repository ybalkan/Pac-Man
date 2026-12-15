[← Back to README](../README.md)

# Notes

> Ragnarok — Yusuf Balkan (ybalkan) & Kerem Şener (ksener)

## Project Overview

Pac-Man is a 42 game development project. The goal is to recreate the classic arcade game in Python using object-oriented programming, an assigned A-Maze-ing package and a compatible graphical library.

The project covers game mechanics, ghost AI, modular architecture, configuration, persistent highscores, project management and distribution.

## Requirements

> Completion date format: DD/MM/YYYY - HH:MM. Mark an item only after verification.

### Core

- [ ] `--/--/---- - --:--` Complete playable object-oriented game.
- [ ] `--/--/---- - --:--` Modular and reusable architecture.
- [ ] `--/--/---- - --:--` MLX or compatible graphical library.
- [ ] `--/--/---- - --:--` JSON configuration with comments.
- [ ] `--/--/---- - --:--` Unmodified assigned A-Maze-ing package.
- [ ] `--/--/---- - --:--` Robust error and resource handling.

### Gameplay

- [ ] `--/--/---- - --:--` At least 10 levels with time limits.
- [ ] `--/--/---- - --:--` Fixed first-level seed and random subsequent mazes.
- [ ] `--/--/---- - --:--` Four-direction player movement and wall collision.
- [ ] `--/--/---- - --:--` Center spawn, three initial lives and respawn.
- [ ] `--/--/---- - --:--` Four autonomous ghosts with chase, escape and respawn behavior.
- [ ] `--/--/---- - --:--` Pacgums in most corridors and four corner super-pacgums.
- [ ] `--/--/---- - --:--` Temporary edible ghost state.
- [ ] `--/--/---- - --:--` Scoring and preservation of score and lives between levels.
- [ ] `--/--/---- - --:--` Level progression, victory and game over.
- [ ] `--/--/---- - --:--` Pause and resume.
- [ ] `--/--/---- - --:--` Useful cheat mode.

### Interface and Highscores

- [ ] `--/--/---- - --:--` Main menu, highscores, instructions and exit.
- [ ] `--/--/---- - --:--` Visible score, lives, level and time during gameplay.
- [ ] `--/--/---- - --:--` Pause menu with resume and main menu options.
- [ ] `--/--/---- - --:--` Victory and game over screens with final score and name input.
- [ ] `--/--/---- - --:--` Persistent top 10 highscores with valid names and scores.
- [ ] `--/--/---- - --:--` Load and save highscores; handle missing or invalid files.

### Delivery

- [ ] `--/--/---- - --:--` Makefile and Python .gitignore.
- [ ] `--/--/---- - --:--` Flake8 and Mypy compliance.
- [ ] `--/--/---- - --:--` English README and project management documentation.
- [ ] `--/--/---- - --:--` Root packaging script or specification.
- [ ] `--/--/---- - --:--` Functional, reproducible game package with instructions.
- [ ] `--/--/---- - --:--` Free, unlisted or private build on a public gaming platform.

## Rules and Restrictions

- Python 3.10 or later; Flake8, type hints, Mypy and PEP 257 docstrings.
- Handle exceptions gracefully without exposing tracebacks. Manage resources properly and use context managers where possible.
- Create local tests for normal cases and edge cases. Test programs are not submitted or graded.
- Use a Python .gitignore. A virtual environment is recommended.
- Review and test AI-generated work with teammates. Both members must understand and take responsibility for the implementation.

### Makefile

Required targets:

- `install`: install dependencies.
- `run`: launch the program.
- `debug`: run in debug mode.
- `clean`: remove temporary files and caches.
- `lint`: run the mandatory checks.

Optional: `lint-strict`.

Mandatory lint commands:

```bash
flake8 .
mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
```

Optional strict lint:

```bash
flake8 .
mypy . --strict
```

## Technical Requirements

### Graphical Library

Use MLX or a similar library. Every graphical library function used must have an MLX equivalent. Verify window creation, drawing, images, keyboard input, events, screen updates, text rendering and cleanup before selecting a library.

#### Choice

- Preferred library: Pygame.
- Reason: Simple and suitable for 2D game development.
- Restriction: Only functions with an MLX equivalent.
- Status: API compatibility verification pending.

#### References

- https://www.pygame.org/docs/
- https://github.com/42Paris/minilibx-linux

### Command Line and Configuration

```bash
python3 pac-man.py config.json
```

Accept exactly one JSON configuration file argument; its filename is not fixed. Reject incorrect argument counts, missing files and invalid input gracefully with clear messages.

Ignore lines starting with `#` before parsing JSON. Additional comment styles are optional. Missing or invalid parameter values require safe defaults or clamping and a log message; unknown keys are ignored. Document the final structure and defaults in the README. Configuration may be changed during evaluation.

Suggested parameters from the subject (not a finalized schema):

- `highscore_filename`: score storage path.
- `level`: array of level configurations containing `width` and `height`.
- `lives`: 3; `pacgum`: 42; `seed`: 42; `level_max_time`: 90 seconds.
- `points_per_pacgum`: 10; `points_per_super_pacgum`: 50; `points_per_ghost`: 200.

### A-Maze-ing Package

Use the assigned package as-is. Do not implement another generator or modify the assigned one. It will be reinstalled during evaluation. Our loader must adapt to its interface, set `perfect=False` and handle generation failures.

Package details recorded during initial inspection: `mazegenerator` v2.1.0, MIT license, no declared external dependencies, `MazeGenerator` class and `list[list[int]]` maze output. Runtime verification is still required.

```bash
pip install mazegenerator-2.1.0-py3-none-any.whl
```

Illustrative usage:

```python
from mazegenerator import MazeGenerator

generator = MazeGenerator(size=(20, 20), perfect=False, seed=42)
maze = generator.maze
```

Other recorded API members: `generate(seed=0)`, `maze_entry`, `maze_exit`, `shortest_path`.

The package documentation reportedly uses a 20x20 default and width/height arguments, while the constructor uses a 15x15 default and `size`. Verify the actual interface, wall encoding, coordinates, seed behavior, dimensions, connectivity, 42 pattern and valid spawn positions before implementation.

### Highscores

Store player names and non-negative integer scores persistently. Names may contain at most 10 characters, using only alphanumeric characters and spaces. Keep the top 10 scores.

Load scores at application startup, display them from the main menu, request a name after victory or defeat, and save the updated ranking. Handle missing or invalid files gracefully. Storage format and tie handling are team decisions.

### Maze and Level Setup

![Level structure](../assets/maze.svg)

The illustration shows initial positions, not an actual generated maze.

The first level uses a fixed seed; subsequent levels use random mazes. Place the player in the center, one ghost and one super-pacgum in each corner, and normal pacgums in most corridors. Ensure collectible positions are reachable.

### Player

![Player movement](../assets/player.svg)

Move in four directions using arrow keys or WASD. Movement is restricted to valid corridors; walls and maze boundaries block movement.

The player starts with three lives. Contact with a non-edible ghost removes one life and respawns the player in the center if lives remain. Losing all lives ends the game. Contact with an edible ghost increases the score instead.

### Ghost AI

![Ghost behavior](../assets/ghost.svg)

Four ghosts move autonomously through corridors. They chase the player normally, flee while edible, and respawn in their original corners after being eaten and waiting for a delay.

Chase strategy, speed, edible duration and respawn delay are team decisions. Distinct personalities inspired by Blinky, Pinky, Inky and Clyde are optional.

### Pacgums and Scoring

![Pacgum types](../assets/pacgum.svg)

Normal pacgums are small dots; super-pacgums are larger dots in the four corners. Collected items disappear. Super-pacgums temporarily make ghosts edible.

Suggested scoring: normal pacgum +10, super-pacgum +50, edible ghost +200. Values are configurable. The score never decreases, including when a life is lost.

Example: 5 normal pacgums + 1 super-pacgum + 1 edible ghost = 300 points with the suggested values.

### Game Progression

Provide at least 10 levels. Eating all pacgums completes the current level. Preserve score and remaining lives when starting the next level, but initialize a new maze, entities, collectibles and timer.

Each level has a configurable time limit (suggested: 90 seconds). Timeout behavior is a team decision. Pause and resume must be supported.

Completing all levels leads to victory; losing all lives leads to game over. Display the final score, request the player's name, save the highscore and return to the main menu.

### User Interface

![Interface concept](../assets/ui.png)

- Main menu: Start Game, View Highscores, Instructions, Exit.
- Gameplay: always display score, lives, level and remaining time.
- Pause menu: Resume or Main Menu.
- Game over and victory: final score and name input; victory includes a congratulatory message.

The illustration is a concept, not a finalized interface. The required name input is not shown; optional menu items and shortcuts are not final decisions.

### Cheat Mode

Provide useful controls for peer evaluation. Suggested features include invincibility, level skip, ghost freeze, extra lives and increased speed. Select features, activation controls and highscore behavior during design.

### Packaging and Deployment

Deliver a fully functional game that can be installed and launched through a public gaming platform as a free, unlisted or private build. Include controls, options and configuration instructions in the package.

Keep the full source in the repository and the packaging script or specification at its root. Verify installation in a clean environment and be prepared to regenerate the package during evaluation.

## Project Management

Team: Ragnarok — Yusuf Balkan (`ybalkan`) and Kerem Şener (`ksener`). Both members participate in development, testing, reviews and technical decisions. Yusuf coordinates subject research and documentation; both members discuss architecture and task allocation.

- `01_notes.md`: requirements, research and alternatives.
- `02_design.md`: architecture, modules and responsibilities.
- `03_plan.md`: task allocation, timeline, actual progress, risks and blockers.
- `04_check.md`: acceptance tests, bugs, fixes and compliance.

Maintain evidence of the team's structured approach, decisions, progress and issue resolution. Task allocation and timeline are not finalized.

## README Requirements

The root README must be in English and begin with:

*This project has been created as part of the 42 curriculum by ybalkan, ksener.*

Required sections:

- **Description:** goals and overview.
- **Instructions:** installation and execution.
- **Resources:** references and how AI was used, including tasks and project parts.
- **Configuration:** structure and defaults.
- **Highscore:** implementation and reasons for the chosen method.
- **Maze Generation:** assigned package integration.
- **Implementation:** technical summary.
- **General Software Architecture:** modules, classes and relationships.
- **Project Management:** overview and link to the management directory.

## Submission and Peer Review

Submit through Git. Only repository contents are evaluated. Verify filenames, mandatory requirements, lint, configuration changes, package regeneration and documentation before submission.

Both members should understand the entire project and be prepared for a possible short recode task, such as modifying behavior, a function, the display or a data structure. Exact recode requirements depend on the evaluation guidelines.

## Learning Notes

Technical research is the next phase. Add short explanations and tested examples as each topic is studied.

Research order: graphical library, assigned maze package, maze representation, game loop, movement and collisions, ghost pathfinding, collectibles and power-ups, game states and timers, configuration and highscores, packaging.

## Possible Approaches

These are candidates for research, not selected implementations.

- **Graphics:** MiniLibX, Pygame, Tkinter or PySDL2. Check every used operation against MLX equivalents.
- **Ghost AI:** distance-based movement, BFS or A*. Random valid movement may supplement a chase strategy but cannot replace the required chase behavior.
- **Highscores:** JSON, CSV or SQLite.
- **Timeout:** restart the level, lose a life or end the game.
- **Packaging:** PyInstaller, Nuitka or cx_Freeze.
- **Distribution:** Itch.io or Steam.

Record comparisons, tests and reasons for final choices here before transferring the selected architecture to `02_design.md`.