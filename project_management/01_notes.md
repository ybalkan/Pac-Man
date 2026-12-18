[Back to README](../README.md) · [Design](02_design.md) · [Plan](03_plan.md) · [Checks](04_check.md)

# Requirements and decisions

Team Ragnarok uses the 42 Pacman subject, version 1.5. The following criteria
describe the submission target. [Acceptance checks](04_check.md) record the
evidence for each area.

## Engineering and input

- Use Python 3.10+, reusable classes and separate modules. Include type hints,
  PEP 257 class and function docstrings, a Python `.gitignore` and a Makefile.
  Use context managers where possible, release resources and report errors
  without uncaught exceptions.
- Provide `install`, `run`, `debug`, `clean` and `lint`. The optional
  `lint-strict` adds mypy strict mode. Keep local test programs outside the
  submission and cover normal and exceptional inputs.
- The Ubuntu build uses Pygame for window, keyboard and drawing operations.
  Chapter IV permits another library if every function used has an MLX equivalent.
  [Design](02_design.md) identifies operations that need comparison.
- Accept one JSON file with any basename. Ignore whole lines starting with
  `#` and unknown keys. Warn and use safe defaults for missing or invalid
  settings. Give clear errors for files that cannot be parsed or opened.
- Use the assigned generator unchanged with `perfect=False`. The loader must
  work after the evaluator reinstalls the wheel and handle generator failures.

## Gameplay and interface

| Area | Acceptance criteria |
| --- | --- |
| Main menu | Start a game, inspect the top ten, read instructions or quit. |
| Levels | At least ten timed mazes. Use a fixed first seed and random later mazes. Carry score and lives forward. |
| Placement | Start in the middle. Place a ghost and a large dot in each corner and small dots in most corridors. |
| Player | Move through corridors in four directions. Start with three lives by default. Lose one on normal contact and respawn centrally if alive. |
| Ghosts | Chase autonomously, flee while edible and return to the original corner after a delay when eaten. |
| Scoring | Award configurable points for each dot type and edible ghosts. Remove collected dots. Never deduct points. |
| Progression | Collect all dots to advance. Win after the last level. Losing all lives or reaching the chosen timeout ends the run. |
| HUD and pause | Show score, lives, level and time during play. Pause, resume or return to the menu. |
| Review | Provide a useful cheat. F1 lets reviewers reach later levels and the victory screen. |
| End screens | Show the final score and request a name on both outcomes. Congratulate the winner. Save and return to the menu. |
| Storage | Load at startup. Keep ten highest non-negative integer scores with names of up to ten letters, digits or spaces. Handle missing and invalid files. |

## Decisions and trade-offs

- **Pathfinding.** Every step has equal cost. BFS gives shortest paths without
  a heuristic. Checking each neighbor when fleeing costs extra searches but
  accounts for intervening walls.
- **Storage.** A JSON list is small enough to sort in memory and simple to
  inspect during review. Pydantic validates file records and settings at the
  boundary. Runtime entities use ordinary Python classes.
- **Time limit.** Timeout ends the run even with lives remaining. Pausing
  suspends gameplay timers so reading the pause menu costs no play time.
- **Distribution.** Build on Ubuntu with PyInstaller for delivery through itch.io. Check the
  installed build independently of the source environment.

## Delivery and peer review

Keep all source and a working packaging script or specification at the repository
root or, for source modules, in their tracked directories. Include controls,
options and configuration instructions in the package. Provide a functional,
free, unlisted or private build on a public gaming platform and be ready to
regenerate it.

The English [README](../README.md) must open with the italic 42 attribution and
cover the goal, installation, execution, references, AI usage, configuration,
highscores, generator, implementation, architecture and project management.
Keep the plan, decisions, risks, tests and fixes in this directory.

Only submitted Git contents count. Both teammates must review AI-assisted work,
understand the project and be ready to explain or modify it during evaluation.
