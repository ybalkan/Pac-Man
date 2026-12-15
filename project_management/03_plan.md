
# Plan

## Team

**Team Name:** Ragnarok

- Yusuf Balkan (ybalkan)
- Kerem Şener (ksener)

## Responsibilities

- Both members actively participate in development.
- Technical decisions are discussed together.
- Tasks are distributed according to experience and workload.
- Each member reviews the other's implementation.
- Components are tested before integration.
- Documentation is updated throughout development.
- Both members understand the complete codebase.

## Development Steps

### Phase 1: Project Setup

- Create the project structure.
- Configure dependencies and development environment.
- Prepare the Makefile and configuration file.
- Install and test the assigned maze generator.

### Phase 2: Core Models and Data

- Implement Pydantic configuration validation.
- Implement direction, maze, player, and ghost models.
- Integrate the external maze generator.
- Implement highscore storage.

### Phase 3: Core Gameplay

- Implement the game engine and game loop.
- Implement level initialization.
- Implement movement and collision detection.
- Implement pacgum collection and scoring.
- Establish basic graphical rendering.

### Phase 4: Ghost AI

- Implement BFS pathfinding.
- Implement chasing and fleeing behaviors.
- Implement edible states and ghost respawning.

### Phase 5: Game Progression

- Implement lives and power-up effects.
- Implement timers and level transitions.
- Implement pause and resume.
- Implement victory and defeat conditions.
- Implement cheat mode.

### Phase 6: User Interface

- Complete graphical rendering.
- Implement menus and HUD.
- Implement highscore and instructions screens.
- Implement victory, game-over, and name input screens.

### Phase 7: Testing and Integration

- Test individual components and complete gameplay.
- Test invalid inputs and edge cases.
- Fix bugs and verify subject compliance.
- Run linting and type checks.

### Phase 8: Packaging and Delivery

- Package and test the application.
- Deploy the game to Itch.io.
- Complete documentation.
- Prepare for peer review.

## Task Distribution

### Yusuf

**Primary Focus:** Core System & AI

Assigned modules:

- `src/models/direction.py`
- `src/models/player.py`
- `src/models/ghost.py`
- `src/models/maze.py`
- `src/ai/pathfinding.py`
- `src/io/config.py`
- `src/io/highscore.py`

Responsibilities:

- Data modeling and Pydantic validation.
- Maze representation and accessibility.
- Player and ghost models.
- BFS pathfinding and ghost behavior.
- Configuration and highscore management.

### Kerem

**Primary Focus:** Gameplay & Rendering

Assigned modules:

- `src/game/engine.py`
- `src/game/level.py`
- `src/game/collision.py`
- `src/game/score.py`
- `src/rendering/renderer.py`
- `src/rendering/menu.py`
- `src/rendering/hud.py`

Responsibilities:

- Game engine and game loop.
- Level management and progression.
- Collision detection and scoring.
- Game states and timers.
- Graphical rendering and user interface.

### Shared Tasks

- External maze generator integration.
- Development environment configuration.
- Technical decisions and module interfaces.
- Component integration.
- Code review and testing.
- Bug fixing.
- Documentation.
- Packaging and deployment.
- Peer review preparation.

Task distribution may be adjusted according to
workload and development progress.

## Timeline

**Planned Duration:** 7 days

### Day 1 — December 15

- Complete project planning.
- Prepare the development environment.
- Install and test dependencies.
- Agree on module interfaces.

### Day 2 — December 16

- Yusuf: Configuration and core models.
- Kerem: Game engine and basic rendering.

### Day 3 — December 17

- Yusuf: Maze model and BFS pathfinding.
- Kerem: Level management, movement, and collisions.

### Day 4 — December 18

- Yusuf: Ghost behavior and highscore management.
- Kerem: Scoring, power-ups, and level progression.

### Day 5 — December 19

- Yusuf: Core system and AI improvements.
- Kerem: Menus, HUD, and cheat mode.
- Shared: Complete component integration.

### Day 6 — December 20

- Complete gameplay testing.
- Fix bugs and edge cases.
- Verify subject compliance.
- Run linting and type checks.
- Package and test the application.

### Day 7 — December 21

- Complete packaging and deployment.
- Perform final acceptance tests.
- Finalize documentation.
- Prepare for peer review.
- Submit the project.

The timeline may be adjusted according to development
progress, technical issues, and team availability.


## Progress

Completed tasks are marked with their actual completion
date and time.

### Preparation

- [x] `--/--/---- - --:--` Repository setup.
- [x] `--/--/---- - --:--` Subject analysis.
- [x] `--/--/---- - --:--` Initial technical research.
- [x] `15/12/2026 - --:--` Software architecture design.
- [x] `15/12/2026 - 18:57` Project structure creation.
- [x] `15/12/2026 - 18:57` External package added.
- [ ] `--/--/---- - --:--` Project planning.
- [ ] `--/--/---- - --:--` Development environment setup.

### Core System & AI — Yusuf

- [ ] `--/--/---- - --:--` Configuration validation.
- [ ] `--/--/---- - --:--` Direction model.
- [ ] `--/--/---- - --:--` Maze model.
- [ ] `--/--/---- - --:--` Player model.
- [ ] `--/--/---- - --:--` Ghost model.
- [ ] `--/--/---- - --:--` BFS pathfinding.
- [ ] `--/--/---- - --:--` Ghost behavior.
- [ ] `--/--/---- - --:--` Highscore management.

### Gameplay & Rendering — Kerem

- [ ] `--/--/---- - --:--` Game engine.
- [ ] `--/--/---- - --:--` Level management.
- [ ] `--/--/---- - --:--` Collision detection.
- [ ] `--/--/---- - --:--` Scoring system.
- [ ] `--/--/---- - --:--` Graphical rendering.
- [ ] `--/--/---- - --:--` Menus.
- [ ] `--/--/---- - --:--` HUD.
- [ ] `--/--/---- - --:--` Game progression.
- [ ] `--/--/---- - --:--` Cheat mode.

### Integration and Testing — Shared

- [ ] `--/--/---- - --:--` External maze generator integration.
- [ ] `--/--/---- - --:--` Component integration.
- [ ] `--/--/---- - --:--` Complete gameplay testing.
- [ ] `--/--/---- - --:--` Error and edge case testing.
- [ ] `--/--/---- - --:--` Bug fixing.
- [ ] `--/--/---- - --:--` Linting and type checking.
- [ ] `--/--/---- - --:--` Subject compliance verification.

### Packaging and Delivery — Shared

- [ ] `--/--/---- - --:--` Application packaging.
- [ ] `--/--/---- - --:--` Packaged application testing.
- [ ] `--/--/---- - --:--` Itch.io deployment.
- [ ] `--/--/---- - --:--` Documentation completion.
- [ ] `--/--/---- - --:--` Final review.
- [ ] `--/--/---- - --:--` Project submission.

## Risks and Problems

### Potential Risks

#### External Maze Generator

- Risk: Package compatibility or unexpected maze output.
- Prevention: Test the package early and adapt our loader
  without modifying the assigned package.

#### Graphical Library

- Risk: Pygame compatibility with subject requirements.
- Prevention: Verify that the graphical functions used
  have MiniLibX equivalents.

#### Module Integration

- Risk: Incompatible interfaces between team members.
- Prevention: Agree on shared data structures and module
  interfaces before implementation.

#### Ghost AI and Performance

- Risk: Incorrect pathfinding or slow ghost movement.
- Prevention: Test BFS independently and avoid unnecessary
  path calculations during the game loop.

#### Game Stability

- Risk: Unexpected collisions, timer errors, or invalid data.
- Prevention: Test edge cases and handle errors gracefully.

#### Packaging and Deployment

- Risk: Missing dependencies or assets in the packaged game.
- Prevention: Test the packaged application before deployment.

#### Time Management

- Risk: Development delays and uneven workload.
- Prevention: Track progress daily, prioritize mandatory
  requirements, and redistribute tasks when necessary.

### Problem Log

No active blockers recorded.

Each encountered problem should include:

- Date.
- Problem description.
- Responsible member.
- Status.
- Solution.