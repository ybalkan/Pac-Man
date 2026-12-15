# Design

## Fundamental Architectural Differences

### A-Maze-ing

A-Maze-ing is an algorithm-oriented project focused on
maze generation, solving, and visualization.

### Pac-Man

Pac-Man is a real-time, interactive, and modular game
that uses an external maze generation package.

### Key Difference

In A-Maze-ing, the maze is the output of the system.
In Pac-Man, the maze is an input to the game system.

- **A-Maze-ing:** Configuration → Maze → Visualization
- **Pac-Man:** Configuration → Maze → Game Engine → Gameplay

## Technical Decisions

- **Language:** Python 3.10+
- **Architecture:** Modular and object-oriented
- **Graphical Library:** Pygame
- **Maze Generation:** External A-Maze-ing package
- **Maze Representation:** 2D list
- **Movement System:** Grid-based movement
- **Ghost Pathfinding:** BFS
- **Game States:** Enum
- **Time Management:** Python time module
- **Configuration:** JSON
- **Highscore Storage:** JSON
- **Packaging:** PyInstaller
- **Deployment:** Itch.io

The project follows a minimal architecture focused on
simplicity, readability, maintainability, and subject compliance.

Technical choices are subject to compatibility testing.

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

The project follows a modular and object-oriented architecture
organized into five main components:

- **Models:** Game entities and shared data structures.
- **Game:** Game loop, levels, collisions, and scoring.
- **AI:** Ghost pathfinding.
- **Rendering:** Game graphics, menus, and HUD.
- **I/O:** Configuration and persistent highscore management.

Each module has a clear responsibility. The architecture
avoids unnecessary complexity while maintaining separation
of concerns, readability, and maintainability.

The external maze generation package is stored in `packages/`
and used without modification.

The packaging structure is subject to compatibility testing.


## File Responsibilities

### Entry Point

- `pac-man.py`: Handles command-line arguments, loads
  configuration, initializes the game, and starts execution.

### Models

- `player.py`: Manages player position, direction,
  movement, and lives.

- `ghost.py`: Manages ghost position, movement,
  BFS pathfinding, edible state, and respawning.

### Game

- `engine.py`: Manages the game loop, game states,
  levels, score, timer, power-ups, and cheat mode.

- `maze.py`: Loads the external maze generator, manages
  maze structure, walls, spawn positions, and pacgums.

- `collision.py`: Checks wall collisions, player-ghost
  collisions, and pacgum collection.

### Rendering

- `renderer.py`: Manages the graphical window, keyboard
  input, maze rendering, characters, and HUD.

- `menu.py`: Manages the main menu, instructions,
  highscores, pause, victory, game-over, and name input screens.

### I/O

- `config.py`: Reads JSON configuration, ignores comment
  lines, validates values, and applies safe defaults.

- `highscore.py`: Loads, validates, sorts, and saves
  the top 10 highscores.

### Project Files

- `config.json`: Default game configuration.
- `requirements.txt`: Project dependencies.
- `Makefile`: Installation, execution, debugging,
  cleaning, and linting commands.
- `build.spec`: Planned application packaging configuration.
- `.gitignore`: Excludes generated and temporary files.
- `README.md`: Project documentation and usage instructions.

## Module Design

### Entry Point

#### pac-man.py

- Handle command-line arguments.
- Load the game configuration.
- Initialize and start the application.
- Handle application shutdown.

### Models

#### direction.py

- Define the four movement directions.
- Manage coordinate changes for each direction.
- Provide opposite direction information.

#### player.py

- Store player position and direction.
- Manage player movement.
- Track remaining lives.
- Handle position reset after losing a life.

#### ghost.py

- Store ghost position, direction, and state.
- Manage chasing and fleeing behaviors.
- Handle edible states.
- Manage respawning after being eaten.

#### maze.py

- Represent the maze structure.
- Manage cell and wall information.
- Check maze boundaries.
- Provide accessible neighboring cells.

### Game

#### engine.py

- Manage the main game loop.
- Coordinate game components.
- Manage game states and level transitions.
- Handle pause and resume operations.
- Manage power-up effects and cheat mode.
- Handle victory and defeat conditions.

#### level.py

- Integrate the assigned maze generation package.
- Initialize each level.
- Determine player and ghost spawn positions.
- Manage regular and super pacgum placement.
- Track remaining pacgums.
- Manage the level timer.
- Determine level completion and timeout.

#### collision.py

- Check movement against maze walls.
- Detect collisions between players and ghosts.
- Detect pacgum collection.

#### score.py

- Track the current game score.
- Calculate points for regular pacgums.
- Calculate points for super pacgums.
- Calculate points for edible ghosts.
- Preserve the score across levels.

### AI

#### pathfinding.py

- Find accessible paths through the maze.
- Calculate shortest paths using BFS.
- Support ghost movement decisions.
- Handle unreachable destinations.

### Rendering

#### renderer.py

- Initialize the graphical window.
- Process keyboard and window events.
- Render the maze, player, ghosts, and pacgums.
- Update the graphical display.
- Release graphical resources.

#### menu.py

- Display the main menu.
- Display highscores and instructions.
- Display the pause menu.
- Display victory and game-over screens.
- Handle menu interactions and player name input.

#### hud.py

- Display the current score.
- Display remaining lives.
- Display the current level.
- Display the remaining time.

### I/O

#### config.py

- Read JSON configuration files.
- Ignore supported comment lines.
- Validate configuration values.
- Apply safe default values.
- Handle configuration errors.

#### highscore.py

- Load existing highscore records.
- Validate player names and scores.
- Sort and maintain the top 10 highscores.
- Save highscore records.
- Handle missing or invalid highscore files.

### Design Principles

- Each module has a clear responsibility.
- Game logic remains independent of rendering.
- Modules avoid duplicated logic.
- The assigned maze generation package remains unmodified.
- Class names, function names, and interfaces are determined
  during implementation.
- Implementation details may evolve without changing the
  overall architecture.

### Data Modeling and Validation

Pydantic is used for structured data modeling and validation.

#### Configuration

- Define configuration data models.
- Validate field types and value ranges.
- Provide safe default values.
- Validate level configurations.
- Handle invalid configuration values gracefully.

#### Highscores

- Define highscore data models.
- Validate player names and scores.
- Ensure consistent data structures.
- Support JSON serialization and deserialization.

#### Runtime Models

Regular Python classes and dataclasses are used for
runtime game entities and frequently updated game states.

Pydantic is primarily used at data input and output boundaries
to avoid unnecessary validation during the game loop.

## Game Flow

## Game Mechanics

## Game Scenarios