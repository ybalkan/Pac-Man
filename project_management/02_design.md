[Back to README](../README.md) · [Requirements](01_notes.md) · [Plan](03_plan.md) · [Checks](04_check.md)

# Software design

## Ownership and data flow

1. [The entry point](../pac-man.py) parses the path with argparse.
   [Configuration](../src/io/config.py) removes comment lines and validates
   the JSON object. The entry point connects the score manager to the renderer
   through load and save callbacks.
2. [Renderer](../src/rendering/renderer.py) opens the window, loads scores and
   handles keyboard events. It owns the main, instructions, highscores, game,
   pause and ending pages. It releases Pygame resources in a `finally` block.
3. [GameEngine](../src/game/engine.py) owns the level, score and four game
   states. Only `PLAYING` accepts movement or advances timers. `PAUSED` keeps
   the level in memory. `GAME_OVER` and `VICTORY` select the ending screen.
4. [Level](../src/game/level.py) builds the board and owns the player, ghosts,
   two sets of collectible positions and remaining time. The models and
   [pathfinding](../src/ai/pathfinding.py) have no dependency on graphics.
5. [Menu](../src/rendering/menu.py) draws the selected page. The
   [HUD](../src/rendering/hud.py) reads current values from the engine.
   The renderer passes the submitted name and score to
   [HighscoreManager](../src/io/highscore.py) and reloads the ranking.

## Maze boundary

Positions use `(x, y)` from the top left. Right increases x and down increases y.
The grid uses `grid[y][x]`. A set bit marks a wall. North, east, south and west
use 1, 2, 4 and 8. [Maze](../src/models/maze.py) rejects empty or ragged grids.
Movement and BFS share its boundary and wall checks.

The loader uses the assigned `mazegen.MazeGenerator` unchanged. Entry and exit
are opposite corners expressed as (row, column). The loader requests
`perfect=False`, obtains `generate().grid` and passes it to `Maze`. Only the
first level receives the configured seed. Later levels use `None`.

The nearest accessible central cell defines the connected component used for
placement. All corners must be reachable. Ghosts and large dots share the four
corners, and small dots cover a majority of reachable cells. The player spawn
remains clear. The loader reports invalid geometry or generator failure to the
entry point as a readable error.

## One gameplay update

The renderer measures elapsed time with `perf_counter` and forwards key presses.
A successful step triggers [collision resolution](../src/game/collision.py).
The engine also resolves contact after ghosts move. Collectibles are removed
before contact is processed. A power-up therefore takes effect on the same step.
A single flag limits life loss to one per check, even with overlapping ghosts.
[Score](../src/game/score.py) applies the configured point values.

The engine checks timeout before advancing ghost timers. Active ghosts chase
or flee every 0.35 seconds. Each eaten ghost has a separate 5-second respawn
timer. The shared edible period lasts 10 seconds. Pausing suspends these timers.
A level transition keeps score and lives and resets the level-specific timers.

## Graphics review

Pygame is the graphics dependency on Ubuntu. MiniLibX is a reference for
the compatibility rule in Chapter IV of the subject. The application neither
imports nor links to MiniLibX. Compare each Pygame function used with the
[Linux MiniLibX API](https://github.com/42Paris/minilibx-linux) during review.

| Pygame operation | MLX comparison |
| --- | --- |
| Display creation, caption and shutdown | Window creation, title and destruction |
| Keyboard and close events | Event hooks and loop |
| Surface fill, lines, circles and rounded rectangles | Pixel or image-buffer drawing |
| Font rendering, text positioning and blitting | String drawing and image placement |
| Display flip | Presenting a completed image to the window |

The table groups operations by purpose. A function-by-function review remains
open, particularly for font metrics and rounded shapes. Frame timing uses
Python's `time` module.
