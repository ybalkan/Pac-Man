*This project has been created as part of the 42 curriculum by ybalkan, ksener.*

# Pac-Man

![Pac-Man banner](assets/banner.png)

## Description

Collect every small and large dot before the level timer runs out. Four ghosts
pursue you through the maze. A large dot (super-pacgum) turns the active ghosts
blue and lets you hunt them for extra points. Clear all ten default levels to win.

This 42 project explores how a Python game can share one maze model across
movement, pathfinding and drawing. It combines an assigned A-Maze-ing generator,
a Pygame interface, configurable rules and a local top-ten leaderboard.

## Instructions

### Install and run on Ubuntu

Use an Ubuntu desktop session with Python 3.10 or later, Make and
[uv](https://docs.astral.sh/uv/). Pygame provides the graphics and keyboard
input. No MiniLibX installation is required.

Start in a fresh checkout on Ubuntu. Keep the assigned wheel in
[packages/](packages/) and create the virtual environment on this machine.
From the repository root, run the following commands.

```sh
make install
source .venv/bin/activate
python3 pac-man.py config.json
```

The Makefile creates a virtual environment and installs Pygame, Pydantic
2, the wheel, Flake8, mypy and PyInstaller from [requirements.txt](requirements.txt).
No separate compilation step is needed for the Python source.

| Command | Purpose |
| --- | --- |
| `make run` | Launch with the supplied configuration using the virtual environment. |
| `make run CONFIG=custom.json` | Use another JSON file. |
| `make debug` | Start the program under Python's debugger. Enter `continue` to run. |
| `make lint` | Run Flake8 and the required mypy checks. |
| `make lint-strict` | Run Flake8 and mypy in strict mode. |
| `make clean` | Remove bytecode and tool caches while keeping the default environment. |

Set `PACMAN_VENV` consistently across Make commands to use a different environment.

### Build and run the Ubuntu package

Build on Ubuntu for the target CPU architecture. Use the activated environment
from the installation step. PyInstaller bundles the local interpreter and native
libraries, so a build from another operating system cannot be used on Ubuntu.

```sh
python3 -m PyInstaller build.spec
cd dist/Pac-Man
./Pac-Man config.json
```

Keep the entire directory together. It contains the executable, supporting
libraries, assets, this guide and the editable configuration. Run from a
writable folder so the leaderboard can be saved. Test the complete folder on
a second Ubuntu installation before the [release check](project_management/04_check.md#release).

### Controls

| Screen | Keys | Action |
| --- | --- | --- |
| Main or pause menu | ↑ / ↓ or W / S | Move the selection. |
| Main or pause menu | Enter or Space | Confirm the selected option. |
| Highscores or Instructions | Esc or Enter | Return to the main menu. |
| Playing | Arrow keys or W / A / S / D | Attempt one cell per key press. Walls block movement. |
| Playing | P or Esc | Pause play and timers. |
| Paused | Esc or Resume | Continue the same game. Main Menu abandons the run without saving. |
| Playing | F1 | Skip a level for peer review. Skipping the last level triggers victory. |
| Victory or Game Over | Type a name, Backspace, Enter | Edit the name, submit the score and return to the main menu. |

Choose **Start Game**, **Highscores**, **Instructions** or **Exit** from the main
menu. During play, the side panel shows score, lives, level and seconds left.
F1 gives no points for skipped items. Skipped runs use the same leaderboard.

## Configuration

Pass exactly one UTF-8 `.json` file. [config.json](config.json) is a complete
example. Edit a copy and restart the program to apply changes. The root must be
a JSON object. A line whose first non-whitespace character is `#` is ignored.
Inline comments and trailing commas are invalid.

| Key | Default | Meaning and accepted range |
| --- | --- | --- |
| `highscore_filename` | `"highscores.json"` | Nonempty path. Relative paths start in the working directory. |
| `lives` | 3 | Starting lives, at least 1. |
| `pacgum` | 42 | Requested small-dot count, at least 1. Coverage and available cells determine the final count. |
| `points_per_pacgum` | 10 | Points per small dot, at least 0. |
| `points_per_super_pacgum` | 50 | Points per large dot, at least 0. |
| `points_per_ghost` | 200 | Points per edible ghost, at least 0. |
| `seed` | 42 | Non-negative first-level seed. Zero is a valid fixed seed. |
| `level_max_time` | 90 | Seconds per level, 1–86,400. |
| `level` | 10 square levels, 20×20 through 29×29 | Ordered array of at least ten objects. Each object sets `width` and `height` in cells. |
| `level[].width`, `level[].height` | 20 each if omitted | Width 9–50 and height 7–50 to fit the generator pattern and display. |

For example, to increase the time limit and keep review scores separate, copy
the supplied file and change `level_max_time` to `120` and `highscore_filename`
to `"review.json"`. Use a score path distinct from the configuration file.

The [validator](src/io/config.py) ignores unknown keys and warns when it uses
defaults. A missing dimension defaults individually. An invalid dimension,
malformed level entry or short array resets the entire level list. An unreadable
file, wrong extension, malformed JSON or non-object root stops configuration
loading with an error. If both file paths resolve to the same file, the game
uses a sibling file ending in `.scores.json` for scores.

## Highscore

The game reads scores at startup and when **Highscores** opens. After a win or
loss, enter 1–10 ASCII letters, digits or spaces, including at least one letter
or digit. Press Enter to submit. Scores must be non-negative integers.

[HighscoreManager](src/io/highscore.py) validates each record, sorts by descending
score and keeps the first ten. Earlier entries win ties. Repeated names are
allowed. A file with one result looks like this.

```json
[
  {"name": "Player 1", "score": 300}
]
```

JSON keeps ten rows easy to inspect and move without a database. A missing file
starts an empty ranking. Unreadable or malformed data produces a warning and an
empty ranking. Invalid rows in a valid list are skipped. Saving creates missing
parent directories and rewrites the list. A write error produces a warning and
the new result may be lost.

## Maze Generation

The assigned [A-Maze-ing wheel](packages/mazegen-1.0.0-py3-none-any.whl) must
remain unchanged. Its `mazegen.MazeGenerator` takes width, height, entry and exit
coordinates, a `perfect` flag and a seed. It returns the wall grid through
`generate().grid`. The project requires `perfect=False` to allow loops.

[Level](src/game/level.py) passes the configured dimensions and opposite
corners in row/column order. The first maze and its dots use the configured
seed. Subsequent levels use `None` for independent random layouts. Generation
errors identify the level that failed.

The player starts on the nearest open cell to the center because the generator
can reserve central cells for its 42 pattern. Each corner holds a ghost and a
large dot. The remaining dots are sampled without replacement from reachable
cells outside the corners and player spawn. At least half the reachable cells
plus one (rounded down) receive small dots, up to the available space.
For example, the default first level has 380 reachable cells, so a request
for 42 becomes 191. The console reports adjustments.

## Implementation

- A normal ghost follows a shortest path found by breadth-first search (BFS).
  An edible ghost chooses the legal neighbor with the longest path back to the
  player. Ghosts move at intervals of 0.35 seconds.
- Collection happens before ghost contact. A large dot starts or refreshes a
  10-second power-up. An eaten ghost disappears and returns to its spawn in
  normal mode after 5 seconds.
- Contact with one or more normal ghosts costs one life per collision check.
  With lives left, the player returns to the initial position. Points never
  decrease. Five small dots, one large dot and one ghost earn 300 default points.
- Clearing both dot types advances the level. Score and lives carry over.
  The maze, characters, dots and timers reset. Running out of time or lives
  ends the game. Clearing the last level displays **YOU WIN!**.

## General Software Architecture

[pac-man.py](pac-man.py) parses the configuration path, creates a
`HighscoreManager` and passes its load and save methods to `Renderer`.
Selecting **Start Game** creates a `GameEngine`.

| Package | Responsibility |
| --- | --- |
| [src/io](src/io/) | `GameConfig`, `LevelConfig` and `HighscoreEntry` validate external data. `HighscoreManager` handles storage. |
| [src/models](src/models/) | `Maze` and `Direction` define legal steps for `Player` and `Ghost`. |
| [src/ai](src/ai/) | `bfs`, `chase` and `flee` use maze neighbors to choose movements. |
| [src/game](src/game/) | `GameEngine` owns the current `Level`, `GameState` and `Score`. It applies collision results and advances timers. |
| [src/rendering](src/rendering/) | `Renderer` processes events and draws the board. `Menu` draws screens and `HUD` displays live statistics. |

## Project Management

Team Ragnarok divided work by module. Yusuf Balkan handled models, pathfinding
and data validation. Kerem Şener handled gameplay, rendering and integration.
Both share testing, review and delivery. The [project management directory](project_management/)
contains the [requirements](project_management/01_notes.md),
[design decisions](project_management/02_design.md),
[plan and progress](project_management/03_plan.md) and
[acceptance tests and issue history](project_management/04_check.md).

## Resources

- [Python JSON documentation](https://docs.python.org/3/library/json.html) and [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/) cover file parsing and validation.
- [Python deque](https://docs.python.org/3/library/collections.html#collections.deque) describes the queue used by BFS.
- [Pygame reference](https://www.pygame.org/docs/) covers the graphics and event APIs used by the project.
- [PEP 257](https://peps.python.org/pep-0257/), [Flake8](https://flake8.pycqa.org/en/latest/) and [mypy](https://mypy.readthedocs.io/en/stable/) cover documentation and code checks.
- [PyInstaller specifications](https://pyinstaller.org/en/stable/spec-files.html) and [itch.io creator documentation](https://itch.io/docs/creators/) cover the planned release process.

### AI Usage

AI assisted with comparing the subject against the repository, editing this
README and the project management documents, checking configuration defaults,
testing highscore validation and adapting the existing loader to the assigned
wheel. It also assisted with placement checks, file error handling, docstrings,
static analysis, automated menu tests and including instructions in the build.
The team is responsible for reviewing the results and explaining the work
during peer evaluation.
