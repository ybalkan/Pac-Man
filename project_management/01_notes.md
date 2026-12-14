# Notes

## Project Overview

Pac-Man is a game development project in the 42 curriculum.

The main goal is to recreate the classic Pac-Man arcade game
using Python and object-oriented programming.

Unlike A-Maze-ing, this project uses an external maze generator
to build a complete and playable game.

### Project Goals

- Game development
- Object-oriented programming
- Modular software architecture
- External package integration
- Ghost AI
- Graphical user interface
- Configuration management
- Highscore management
- Error handling
- Project management
- Game packaging and deployment

### General System Flow

```mermaid
flowchart TD
    A[Configuration] --> B[A-Maze-ing Package]
    B --> C[Generated Maze]
    C --> D[Pac-Man Game]
    D --> E[Graphical Interface]
    D --> F[Highscore System]
```

## Requirements

> Date format: DD/MM/YYYY - HH:MM

### Core Requirements

- [ ] `--/--/---- - --:--` Complete and playable Pac-Man game.
- [ ] `--/--/---- - --:--` Object-oriented programming.
- [ ] `--/--/---- - --:--` Modular and reusable architecture.
- [ ] `--/--/---- - --:--` MLX or a compatible graphical library.
- [ ] `--/--/---- - --:--` JSON configuration with comment support.
- [ ] `--/--/---- - --:--` External A-Maze-ing package integration.
- [ ] `--/--/---- - --:--` Persistent highscore system.
- [ ] `--/--/---- - --:--` Robust error handling.

### Game Requirements

- [ ] `--/--/---- - --:--` At least 10 playable levels.
- [ ] `--/--/---- - --:--` Fixed seed for the first level.
- [ ] `--/--/---- - --:--` Random maze generation for subsequent levels.
- [ ] `--/--/---- - --:--` Player movement in four directions.
- [ ] `--/--/---- - --:--` Player starts in the center of the maze.
- [ ] `--/--/---- - --:--` Player starts with 3 lives.
- [ ] `--/--/---- - --:--` Four autonomous ghosts.
- [ ] `--/--/---- - --:--` Ghost chasing and escaping behavior.
- [ ] `--/--/---- - --:--` Ghost respawn system.
- [ ] `--/--/---- - --:--` Pacgums in most corridors.
- [ ] `--/--/---- - --:--` Super-pacgums in four corners.
- [ ] `--/--/---- - --:--` Collision detection.
- [ ] `--/--/---- - --:--` Scoring system.
- [ ] `--/--/---- - --:--` Level time limit.
- [ ] `--/--/---- - --:--` Level progression.
- [ ] `--/--/---- - --:--` Pause and resume.
- [ ] `--/--/---- - --:--` Cheat mode.

### User Interface Requirements

- [ ] `--/--/---- - --:--` Main menu.
- [ ] `--/--/---- - --:--` Game screen.
- [ ] `--/--/---- - --:--` Highscore screen.
- [ ] `--/--/---- - --:--` Instructions screen.
- [ ] `--/--/---- - --:--` Pause menu.
- [ ] `--/--/---- - --:--` Game over screen.
- [ ] `--/--/---- - --:--` Victory screen.
- [ ] `--/--/---- - --:--` Player name input.
- [ ] `--/--/---- - --:--` Score, lives, level and time display.

### Highscore Requirements

- [ ] `--/--/---- - --:--` Persistent score storage.
- [ ] `--/--/---- - --:--` Top 10 scores.
- [ ] `--/--/---- - --:--` Player name validation.
- [ ] `--/--/---- - --:--` Score validation.
- [ ] `--/--/---- - --:--` Load scores at game start.
- [ ] `--/--/---- - --:--` Save scores at game end.
- [ ] `--/--/---- - --:--` Handle missing or invalid files.

### Delivery Requirements

- [ ] `--/--/---- - --:--` Makefile.
- [ ] `--/--/---- - --:--` English README documentation.
- [ ] `--/--/---- - --:--` Project management documentation.
- [ ] `--/--/---- - --:--` Packaging script at the repository root.
- [ ] `--/--/---- - --:--` Fully functional packaged game.
- [ ] `--/--/---- - --:--` Free, unlisted or private build on a public gaming platform.
- [ ] `--/--/---- - --:--` In-package game instructions.

## Rules and Restrictions

## Technical Research

## Possible Approaches

## Learning Notes