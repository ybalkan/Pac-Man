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
│   │   ├── player.py
│   │   └── ghost.py
│   │
│   ├── game/
│   │   ├── __init__.py
│   │   ├── engine.py
│   │   ├── maze.py
│   │   └── collision.py
│   │
│   ├── rendering/
│   │   ├── __init__.py
│   │   ├── renderer.py
│   │   └── menu.py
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

The project follows a minimal, modular, and object-oriented
architecture organized into four main components:

- **Models:** Player and ghost entities.
- **Game:** Game logic, maze management, and collisions.
- **Rendering:** Graphical interface and menus.
- **I/O:** Configuration and persistent highscore management.

Game logic remains independent of the graphical library.

The external maze generation package is stored in `packages/`
and used without modification.

The packaging structure is subject to compatibility testing.

## File Responsibilities

## Classes and Functions

## Game Flow

## Game Mechanics

## Game Scenarios