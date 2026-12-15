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

### Maze and Level Structure

- The game contains at least 10 levels.
- Mazes are generated using the assigned external package.
- The first level uses a fixed seed.
- Subsequent levels use randomly generated mazes.
- The player starts in the center of the maze.
- Four ghosts start in the four corners.

### Player

- Moves in four directions using keyboard controls.
- Moves only through accessible corridors.
- Starts with three lives by default.
- Loses a life when touching a non-edible ghost.
- Respawns in the center after losing a life.
- Loses the game when no lives remain.

### Ghosts

- Move autonomously through accessible corridors.
- Chase the player using BFS pathfinding.
- Move away from the player when edible.
- Temporarily disappear when eaten.
- Respawn at their original corners after a delay.

### Pacgums and Power-ups

- Regular pacgums are placed in most corridors.
- Super-pacgums are placed in the four corners.
- Collected pacgums are removed from the maze.
- Super-pacgums temporarily make ghosts edible.
- Ghosts return to their normal state when the effect expires.

### Scoring

- Regular pacgums increase the score.
- Super-pacgums provide additional points.
- Eating edible ghosts provides additional points.
- Point values are defined in the configuration.
- The score never decreases.

### Level Progression

- Each level has a time limit.
- Collecting all pacgums completes the level.
- Score and remaining lives are preserved between levels.
- Level-specific states are reset when a new level begins.
- Completing all levels results in victory.

### Pause

- Player and ghost movements are suspended.
- Level and power-up timers are suspended.
- Gameplay continues from the previous state when resumed.

### Cheat Mode

Cheat mode facilitates peer review and gameplay testing.

Proposed features:

- Invincibility.
- Level skipping.
- Ghost freezing.
- Extra lives.
- Increased player speed.

### Pending Decisions

- Timeout behavior.
- Player and ghost movement speeds.
- Power-up duration.
- Ghost respawn delay.
- Ghost behavior variations.
- Cheat activation controls.

## Game Scenarios

### Scenario 1: Starting a New Game

- The player selects Start Game.
- The score is initialized to zero.
- The player receives the configured number of lives.
- The first level is generated.
- Gameplay begins.

### Scenario 2: Movement and Walls

- The player attempts to move in a direction.
- If the corridor is accessible, movement is allowed.
- If a wall blocks the direction, movement is prevented.

### Scenario 3: Collecting a Pacgum

- The player reaches a cell containing a pacgum.
- The pacgum is removed.
- The score increases.

### Scenario 4: Collecting a Super-Pacgum

- The player collects a super-pacgum.
- The score increases.
- Ghosts become temporarily edible.
- Ghosts move away from the player.
- The effect expires after a defined duration.

### Scenario 5: Collision with a Normal Ghost

- The player touches a non-edible ghost.
- The player loses one life.
- If lives remain, the player respawns in the center.
- Otherwise, the game ends.

### Scenario 6: Collision with an Edible Ghost

- The player touches an edible ghost.
- The score increases.
- The ghost temporarily disappears.
- The ghost respawns at its original corner after a delay.

### Scenario 7: Level Completion

- The player collects all remaining pacgums.
- The current level is completed.
- Score and remaining lives are preserved.
- The next level begins.

### Scenario 8: Level Timeout

- The level timer reaches zero.
- The configured timeout behavior is applied.

The exact timeout behavior remains to be decided.

### Scenario 9: Pause and Resume

- The player pauses the game.
- Gameplay and timers are suspended.
- The player resumes the game or returns to the main menu.

### Scenario 10: Victory

- The player completes all levels.
- The victory screen displays the final score.
- The player enters a name.
- The highscore records are updated.
- The main menu is displayed.

### Scenario 11: Game Over

- The player loses all remaining lives.
- The game-over screen displays the final score.
- The player enters a name.
- The highscore records are updated.
- The main menu is displayed.

### Scenario 12: Cheat Mode

- Cheat mode is activated.
- The reviewer uses the available cheat features.
- Specific game mechanics can be tested more easily.