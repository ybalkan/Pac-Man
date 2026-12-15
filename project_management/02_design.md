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

## File Responsibilities

## Classes and Functions

## Game Flow

## Game Mechanics

## Game Scenarios