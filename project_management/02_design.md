[← Back to README](../README.md)

# Design

## Project Overview

Pac-Man is a real-time, interactive game developed using
a modular and object-oriented architecture.

Unlike A-Maze-ing, where the maze is the final output,
Pac-Man uses the generated maze as an input to the game system.

The architecture focuses on simplicity, readability,
maintainability, and subject compliance.

## Technical Decisions

- **Language:** Python 3.10+
- **Architecture:** Modular and object-oriented
- **Graphical Library:** Pygame
- **Data Validation:** Pydantic
- **Runtime Models:** Python classes and dataclasses
- **Maze Generation:** Assigned external A-Maze-ing package
- **Maze Representation:** 2D list
- **Movement System:** Grid-based movement
- **Ghost Pathfinding:** BFS
- **Game States:** Enum
- **Time Management:** Python time module
- **Configuration:** JSON
- **Highscore Storage:** JSON
- **Packaging:** PyInstaller
- **Deployment:** Itch.io

Technical choices are subject to compatibility testing
and may be adjusted during implementation.

### Gameplay Defaults

- Level timeout ends the game.
- Ghosts move every 0.35 seconds.
- Super-pacgum effect lasts 10 seconds.
- Eaten ghosts respawn after 5 seconds.
- F1 skips the current level for peer review.

### Pygame and MiniLibX Compatibility

- Window creation and cleanup map to `mlx_new_window` and
  `mlx_destroy_window`.
- Keyboard events map to `mlx_hook`.
- Primitive drawing maps to pixel/image drawing.
- Text rendering maps to `mlx_string_put`.
- Display refresh maps to the MLX event loop.
- Frame timing uses Python's `time` module, not Pygame's timer API.

## Project Structure

```text
Pac-Man/
├── assets/
├── packages/
├── project_management/
│   ├── 01_notes.md
│   ├── 02_design.md
│   ├── 03_plan.md
│   └── 04_check.md
│
├── src/
│   ├── __init__.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── direction.py
│   │   ├── player.py
│   │   ├── ghost.py
│   │   └── maze.py
│   │
│   ├── game/
│   │   ├── __init__.py
│   │   ├── engine.py
│   │   ├── level.py
│   │   ├── collision.py
│   │   └── score.py
│   │
│   ├── ai/
│   │   ├── __init__.py
│   │   └── pathfinding.py
│   │
│   ├── rendering/
│   │   ├── __init__.py
│   │   ├── renderer.py
│   │   ├── menu.py
│   │   └── hud.py
│   │
│   └── io/
│       ├── __init__.py
│       ├── config.py
│       └── highscore.py
│
├── pac-man.py
├── config.json
├── requirements.txt
├── Makefile
├── build.spec
├── .gitignore
└── README.md
```

The assigned maze generation package is stored in `packages/`
and used without modification.

## Module Design

### Entry Point

- `pac-man.py`: Handles command-line arguments, loads
  configuration, initializes the application, and starts
  the game engine.

### Models

Represents game entities and shared data structures.

- `direction.py`: Defines movement directions, coordinate
  changes, and opposite directions.
- `player.py`: Manages player position, direction,
  movement, lives, and respawning.
- `ghost.py`: Manages ghost position, movement, behavior,
  edible states, and respawning.
- `maze.py`: Represents the maze, walls, boundaries,
  and accessible neighboring cells.

### Game

Manages game rules, progression, and runtime behavior.

- `engine.py`: Coordinates the game loop, game states,
  pause, power-up effects, cheat mode, victory, and defeat.
- `level.py`: Integrates the external maze generator,
  initializes levels, determines spawn positions,
  manages pacgums, and tracks the level timer.
- `collision.py`: Detects blocked movements,
  player-ghost collisions, and pacgum collection.
- `score.py`: Calculates and maintains the game score.

### AI

Manages pathfinding for autonomous ghost movement.

- `pathfinding.py`: Calculates accessible and shortest
  paths using BFS and handles unreachable destinations.

### Rendering

Manages the graphical interface and user interaction.

- `renderer.py`: Initializes the graphical window,
  receives input events, renders game entities,
  updates the display, and releases graphical resources.
- `menu.py`: Manages main menu, instructions, highscores,
  pause, victory, game-over, and player name input screens.
- `hud.py`: Displays score, remaining lives,
  current level, and remaining time.
- `Renderer` receives a highscore loader returning `(name, score)` rows and
  a saver accepting `(name, score)`.

### I/O

Manages external data and persistent storage.

- `config.py`: Reads JSON configuration, ignores supported
  comment lines, validates values using Pydantic,
  and applies safe defaults.
- `highscore.py`: Loads, validates, sorts, and saves
  the top 10 highscores using Pydantic and JSON.

### Project Files

- `config.json`: Default game configuration.
- `requirements.txt`: Project dependencies.
- `Makefile`: Installation, execution, debugging,
  cleaning, and linting commands.
- `build.spec`: Planned application packaging configuration.
- `.gitignore`: Excludes generated and temporary files.
- `README.md`: Project documentation and usage instructions.

## Module Relationships

- The entry point initializes the game engine.
- The game engine coordinates all game components.
- The level module uses the assigned maze generator.
- Models provide data for game logic, AI, and rendering.
- Ghost behavior uses pathfinding and maze information.
- Collision detection uses maze and entity positions.
- Rendering displays game state and forwards user input.
- I/O modules handle configuration and highscore data.

### Design Principles

- Each module has a clear responsibility.
- Game logic remains independent of rendering.
- Models remain independent of graphical libraries.
- Rendering does not determine game outcomes.
- Circular dependencies and duplicated logic are avoided.
- Class names, function names, and interfaces are
  determined during implementation.

## Game Flow

1. Load configuration and highscores.
2. Initialize the graphical interface.
3. Display the main menu.
4. Start a new game and initialize the first level.
5. Run the game loop.
6. Progress through levels until victory or defeat.
7. Display the final score and request the player's name.
8. Save highscores and return to the main menu.
9. Release resources when the application exits.

### Game Loop

- Process user input.
- Update player and ghost movements.
- Detect and process collisions.
- Process pacgum collection and scoring.
- Update timers and power-up effects.
- Check level completion and game-ending conditions.
- Render the current game state and HUD.

### Game States

- Main Menu
- Highscores
- Instructions
- Playing
- Paused
- Game Over
- Victory

## Game Mechanics

### Maze and Levels

- The game contains at least 10 levels.
- Mazes are generated using the assigned package.
- The PERFECT parameter is set to False.
- The first level uses a fixed seed.
- Subsequent levels use randomly generated mazes.
- The player starts in the center of the maze.
- Four ghosts start in the four corners.

### Player

- Moves in four directions using arrow keys or WASD.
- Moves only through accessible corridors.
- Starts with three lives by default.
- Loses a life when touching a non-edible ghost.
- Respawns in the center if lives remain.
- Loses the game when no lives remain.

### Ghosts

- Move autonomously through accessible corridors.
- Chase the player using BFS pathfinding.
- Move away from the player when edible.
- Temporarily disappear when eaten.
- Respawn at their original corners after a delay.

### Pacgums and Scoring

- Regular pacgums are placed in most corridors.
- Super-pacgums are placed in the four corners.
- Collected pacgums are removed from the maze.
- Super-pacgums temporarily make ghosts edible.
- Ghosts return to their normal state when the effect expires.
- Collecting pacgums and eating edible ghosts increases the score.
- Point values are defined in the configuration.
- The score never decreases.

### Level Progression

- Each level has a time limit.
- Collecting all pacgums completes the current level.
- Score and remaining lives are preserved between levels.
- Level-specific states are reset when a new level begins.
- Completing all levels results in victory.

### Pause

- Gameplay and gameplay-related timers are suspended.
- The player can resume from the previous state
  or return to the main menu.

### Cheat Mode

Cheat mode facilitates peer review and gameplay testing.

Proposed features:

- Invincibility.
- Level skipping.
- Ghost freezing.
- Extra lives.
- Increased player speed.

## Data Flow

### Configuration

JSON configuration is read and validated using Pydantic.
Missing or invalid values are handled explicitly with safe
defaults before the configuration is passed to the game engine.

### Maze

Level settings are passed to the assigned maze generator.
The generated data is converted into the internal maze model
and shared with game logic, pathfinding, and rendering.

### Runtime

The game engine coordinates player input, entity movement,
collisions, scoring, timers, and game states.

Regular Python classes and dataclasses represent frequently
updated runtime data without unnecessary validation overhead.

Rendering receives the current game state for display.

### Highscores

Highscores are loaded at application startup.

When the game ends, the player's name and final score
are validated using Pydantic. The top 10 records are
maintained and saved to JSON.

Missing or invalid highscore files are handled gracefully.

## Pending Decisions

- Player movement speed and ghost behavior variations.
- Peer verification of Pygame/MiniLibX API compatibility.
- Packaging and deployment compatibility.


## Module Interfaces

All modules should follow the same data conventions to ensure compatibility during development and integration.

- Maze: `list[list[int]]`
- Position: `tuple[int, int]`
- Direction: `Enum`
- Walls: Bitmask
- Lives and score: `int`
- Time: `float` (seconds)
- Game state: `Enum`
- Configuration: Pydantic `BaseModel`

### Coordinate System

- Positions are represented as `(x, y)`.
- The top-left corner is `(0, 0)`.
- X increases to the right.
- Y increases downwards.
- Maze cells are accessed using `maze[y][x]`.

### Direction System

- North: 1
- East: 2
- South: 4
- West: 8

### Integration Rules

- Game logic and rendering must remain independent.
- All modules must use the same coordinate and direction conventions.
- Shared interfaces must be agreed upon before implementation.
- Class and function names will be determined during development.
