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

## Module Relationships

### Entry Point

The entry point loads the configuration, initializes
the game, and starts the application.

### Models

Models represent game entities and shared data structures.

They provide the information required by game logic,
pathfinding, and rendering without depending on
the graphical library.

### Game

The game engine coordinates all game components.

It manages player and ghost interactions, level progression,
collisions, scoring, and game states.

The level module uses the assigned maze generation package
to prepare playable levels.

### AI

The AI module uses maze information to calculate
accessible paths.

Ghosts use these paths to make movement decisions.

### Rendering

The rendering modules receive game state information
and display it to the player.

User input is forwarded to the game engine.

Rendering modules do not modify game rules or
calculate game outcomes.

### I/O

The I/O modules manage configuration and highscore data.

Pydantic ensures that external data is validated
before being used by the game.

### Dependency Principles

- The game engine coordinates the application.
- Models remain independent of rendering and I/O.
- AI depends on maze information.
- Rendering does not control game logic.
- I/O handles external data and validation.
- Circular dependencies must be avoided.

## Game Flow

### 1. Application Startup

- Read command-line arguments.
- Load and validate the configuration.
- Load saved highscores.
- Initialize the graphical interface.
- Display the main menu.

### 2. Main Menu

The player can:

- Start a new game.
- View highscores.
- View instructions.
- Exit the application.

### 3. Game Initialization

- Initialize the score and lives.
- Load the first level.
- Generate the maze using the assigned package.
- Place the player, ghosts, and pacgums.
- Start the level timer.

### 4. Gameplay

- Process player input.
- Update player and ghost movements.
- Check collisions.
- Process pacgum collection.
- Update score and power-up effects.
- Update the remaining time.
- Render the game and HUD.
- Check level completion and defeat conditions.

### 5. Pause

- Suspend gameplay and timers.
- Allow the player to resume the game.
- Allow the player to return to the main menu.

### 6. Level Progression

- Complete the level when all pacgums are collected.
- Preserve the current score and remaining lives.
- Load the next level.
- Reset level-specific states and timers.

### 7. Game Completion

- Display the victory screen after completing all levels.
- Display the game-over screen when no lives remain.
- Display the final score.
- Request the player's name.
- Update and save highscores.
- Return to the main menu.

### 8. Application Shutdown

- Release graphical resources.
- Close the application safely.
## Game Mechanics

## Game Scenarios