[Back to README](../README.md) · [Requirements](01_notes.md) · [Design](02_design.md) · [Checks](04_check.md)

# Team plan and progress

## Team Ragnarok

- **Yusuf Balkan (`ybalkan`)** — subject analysis, documentation, direction,
  maze, player and ghost models, BFS, configuration and highscore validation.
- **Kerem Şener (`ksener`)** — game engine, levels, collisions, score, rendering,
  menus, HUD, entry point and highscore integration.
- **Shared** — architecture decisions, integration, code review, tests,
  packaging, platform delivery and submission.

The team divided tasks by module and documented shared interfaces in the
[design](02_design.md). The [checklist](04_check.md) separates recorded tests
from open checks and links issues to the affected components.

## Planned sequence and actual progress

| Phase | Planned outcome | Evidence and remaining work |
| --- | --- | --- |
| 1. Preparation | Agree on scope and repository structure | Requirements, Makefile, module directories and wheel are tracked. |
| 2. Core | Define models, settings and engine | Models and validation are implemented. Component checks are recorded. |
| 3. Movement | Share maze rules across movement, BFS and collisions | Shared neighbor checks and collision handling are present. The loader uses the assigned wheel directly. |
| 4. Progression | Connect ghosts, scores and level transitions | Engine and storage are implemented. Saved rankings passed isolated tests. Automated transitions covered all ten levels. |
| 5. Interface | Connect menus, HUD, keyboard and review controls | Rendering and F1 handling are present. Simulated keyboard events covered menu navigation and victory. |
| 6. Verification | Check integration and build a package | Both lint targets passed. The root specification includes controls and configuration instructions. |
| 7. Delivery | Test a clean install and share a private build | The Ubuntu package and platform installation still need verification. |

## Risks and mitigation

| Risk | Review action |
| --- | --- |
| A different generator remains installed locally | Use a fresh environment with only the assigned wheel and check the import, rectangular grids and repeatability. |
| Unreachable or sparse dots | Compare reachable cells with dot positions and corridor coverage on every default size. |
| Unclear MLX equivalence | Compare each graphics call with the corresponding MLX operation before sign-off. |
| Slow ghost decisions | Exercise all four ghosts in flee mode on the largest board and check input response. |
| Lost scores | Test malformed data, ties and write failures using a temporary score path. |
| Build relies on the developer environment | Regenerate from the tracked specification and launch a downloaded copy on a clean Ubuntu desktop. |

## Handoff

The [acceptance record](04_check.md) distinguishes source tests, local package
checks and platform delivery. An Ubuntu desktop playthrough and a private platform
installation remain separate checks. No team conflict was recorded.
