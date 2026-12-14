*This project has been created as part of the 42 curriculum by ybalkan, ksener.*

# Pac-Man

> Ghosts! More ghosts!

## Description

## Instructions

## Resources

### References

### AI Usage

## Configuration

## Highscore

## Maze Generation

## Implementation

## General Software Architecture

### Fundamental Architectural Differences

#### A-Maze-ing

A-Maze-ing is an algorithm-oriented project focused on maze
generation, solving, and visualization.

```text
       Configuration
             │
             ▼
       Maze Generator
             │
             ▼
        Maze Solver
             │
             ▼
       Visualization
```

#### Pac-Man

Pac-Man is a game development project focused on building
a real-time, interactive, and modular game using an external
maze generation package.

```text
                  JSON Configuration
                          │
                          ▼
              External A-Maze-ing Package
                          │
                          ▼
                     Game Engine
                          │
        ┌───────────┬─────┴─────┬───────────┐
        ▼           ▼           ▼           ▼
      Player     Ghost AI   Collision    Scoring
        │           │           │           │
        └───────────┴─────┬─────┴───────────┘
                          ▼
              Graphical User Interface
```

#### Key Difference

In A-Maze-ing, the maze is the output of the system.
In Pac-Man, the maze is an input to the game system.

- **A-Maze-ing:** Configuration → Maze → Visualization
- **Pac-Man:** Configuration → Maze → Game Engine → Gameplay

## Project Management

## Project Progress