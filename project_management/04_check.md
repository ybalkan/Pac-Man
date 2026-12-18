[Back to README](../README.md)

# Verified checks

- [x] All five unit tests, Flake8 and both mypy checks passed.
- [x] Configuration tests covered comments, defaults, invalid JSON and CLI errors.
- [x] All ten generated mazes passed connectivity, corner placement and dot coverage checks.
- [x] Movement and pathfinding tests covered walls, boundaries, chase and flee.
- [x] Simulated level transitions preserved scores and remaining lives.
- [x] Timer tests covered pause, resume, timeout and power-up expiration.
- [x] Simulated menu input covered F1 skips, victory, name entry and score saving.
- [x] Highscore tests covered invalid records, ties and top-ten persistence.

## Issues and fixes

- The [level loader](../src/game/level.py) now uses the assigned wheel unchanged.
- Large dots share the four corner cells with ghosts.
- Overlapping ghosts now cost one life per collision check.

## Release

The local macOS build passed startup and shutdown checks with a simulated
display. These results cover the local build only. Ubuntu is the release target.
