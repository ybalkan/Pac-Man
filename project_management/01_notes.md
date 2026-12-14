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

### General Rules

- Python 3.10 or later must be used.
- All code must follow the flake8 coding standard.
- Exceptions must be handled gracefully.
- Unhandled exceptions during evaluation make the project non-functional.
- Resources must be managed properly to prevent leaks.
- Context managers should be used where possible.
- Type hints must be used where applicable.
- All functions must pass mypy without errors.
- Functions and classes must include PEP 257 compliant docstrings.

### Makefile Rules

| Rule | Description | Status |
|---|---|---|
| install | Install project dependencies | Mandatory |
| run | Execute the main program | Mandatory |
| debug | Execute the program in debug mode | Mandatory |
| clean | Remove temporary files and caches | Mandatory |
| lint | Run flake8 and mypy checks | Mandatory |
| lint-strict | Run strict type checking | Optional |

#### Mandatory Lint Commands

```bash
flake8 .
mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
```

#### Optional Strict Lint Commands

```bash
flake8 .
mypy . --strict
```

### Development Guidelines

- Create tests to verify project functionality.
- Cover edge cases and error scenarios.
- Test programs are not submitted or graded.
- Include a .gitignore file for Python artifacts.
- Use a virtual environment for dependency isolation (recommended).

### AI Usage Rules

- Use AI to reduce repetitive and tedious tasks.
- Think about the problem before writing prompts.
- Review, question and test AI-generated content.
- Seek peer review and feedback.
- Fully understand all AI-generated content before using it.
- Take responsibility for the final implementation.
- Be able to explain technical decisions during evaluation.

## Technical Research

### Graphical Library

#### Subject Restrictions

- MLX or a similar graphical library must be used.
- Every graphical library function used must have an MLX equivalent.
- Functions without an MLX equivalent are not allowed.

#### Required Graphical Operations

- Window creation and management.
- Image creation and rendering.
- Drawing game elements.
- Keyboard input handling.
- Event handling.
- Screen updates.
- Text rendering.
- Resource cleanup.

#### Library Candidates

| Library | Language | Status |
|---|---|---|
| MiniLibX | C / Python bindings | Pending research |
| Pygame | Python | Pending research |
| Tkinter | Python | Pending research |
| PySDL2 | Python | Pending research |

#### Selection Criteria

- Compatibility with subject restrictions.
- Ease of development.
- Python integration.
- Performance.
- Cross-platform support.
- Packaging and deployment compatibility.

#### Final Decision

Pending technical research and team discussion.

### Command Line Interface (CLI)

#### Program Usage

```bash
python3 pac-man.py config.json
```

#### Subject Requirements

- The main script must be named pac-man.py.
- The program must accept exactly one argument.
- The argument must be a JSON configuration file.
- The configuration filename is not fixed.
- Errors must be handled gracefully.
- Error messages must be clear and understandable.
- Python tracebacks must not be displayed to the user.

#### Input Scenarios

| Command | Expected Behavior |
|---|---|
| python3 pac-man.py config.json | Load configuration and start |
| python3 pac-man.py custom.json | Load configuration and start |
| python3 pac-man.py | Display an error |
| python3 pac-man.py a.json b.json | Display an error |
| python3 pac-man.py missing.json | Display an error |
| python3 pac-man.py config.txt | Display an error |

#### General Execution Flow

```mermaid
flowchart TD
    A[Start Program] --> B{Valid Arguments?}
    B -->|No| C[Display Error]
    B -->|Yes| D{JSON File Exists?}
    D -->|No| C
    D -->|Yes| E[Load Configuration]
    E --> F[Validate Configuration]
    F --> G[Initialize Game]
    G --> H[Main Menu]
    C --> I[Exit Program]
```

#### Implementation Decision

Pending software architecture design.

### Configuration

#### Subject Requirements

- The configuration file must use JSON format.
- Lines starting with # must be ignored as comments.
- Additional comment styles are optional.
- The configuration structure can be defined by the team.
- Configuration keys must be documented in the README.
- Safe default values must be provided.
- The configuration will be modified during evaluation.

#### Suggested Configuration Parameters

| Parameter | Suggested Default | Description |
|---|---|---|
| highscore_filename | Not specified | Highscore storage file |
| level | Not specified | Array of level configurations |
| width | Not specified | Maze width |
| height | Not specified | Maze height |
| lives | 3 | Initial player lives |
| pacgum | 42 | Pacgum count |
| points_per_pacgum | 10 | Points per pacgum |
| points_per_super_pacgum | 50 | Points per super-pacgum |
| points_per_ghost | 200 | Points per eaten ghost |
| seed | 42 | Maze generation seed |
| level_max_time | 90 | Level time limit in seconds |

#### Faulty Configuration Handling

| Scenario | Expected Behavior |
|---|---|
| Missing key | Use a safe default and log a message |
| Invalid value | Clamp to a safe value or use a default and log a message |
| Unknown key | Ignore the key |
| Missing configuration file | Display a clear error |
| Invalid JSON format | Handle the error gracefully |
| Comment line | Ignore the line |

#### Configuration Processing Flow

```mermaid
flowchart TD
    A[Configuration File] --> B[Read File]
    B --> C[Remove Comment Lines]
    C --> D[Parse JSON]
    D --> E[Validate Parameters]
    E --> F{Valid Value?}
    F -->|Yes| G[Use Provided Value]
    F -->|No| H[Apply Safe Default]
    H --> I[Log Message]
    G --> J[Validated Configuration]
    I --> J
    J --> K[Initialize Game]
```

#### Implementation Decision

- Configuration structure: Pending.
- Configuration parser: Pending.
- Validation method: Pending.
- Default values and limits: Pending.

### A-Maze-ing Package Integration

#### Subject Requirements

- An external A-Maze-ing package must be used.
- Writing a custom maze generator is not allowed.
- The assigned package must be used without modification.
- The package will be reinstalled during peer evaluation.
- Our loader must adapt to the assigned package interface.
- The PERFECT parameter must be set to False.
- Maze generation errors must be handled gracefully.

#### Package Information

| Property | Value |
|---|---|
| Package name | mazegenerator |
| Package version | 2.1.0 |
| Package archive | mazegenerator-2.1.0-py3-none-any.whl |
| Package format | Python Wheel |
| Package source | Another 42 team |
| License | MIT |
| Package modification | Not allowed |
| Main class | MazeGenerator |
| Declared external dependencies | None |
| PERFECT | False |
| Output format | list[list[int]] |

#### Package Structure

```text
mazegenerator-2.1.0-py3-none-any.whl
├── mazegenerator/
│   ├── __init__.py
│   └── mazegenerator.py
└── mazegenerator-2.1.0.dist-info/
    ├── METADATA
    ├── WHEEL
    ├── top_level.txt
    └── RECORD
```

#### Package Installation

```bash
pip install mazegenerator-2.1.0-py3-none-any.whl
```

The package must be installed without modifying its source code.

#### Package Interface

```python
from mazegenerator import MazeGenerator

generator = MazeGenerator(
    size=(20, 20),
    perfect=False,
    seed=42
)

maze = generator.maze
```

This is an illustrative usage example.
The final maze dimensions will be defined during software design.

#### Public API

| Property / Method | Description |
|---|---|
| MazeGenerator() | Initialize the maze generator |
| generate(seed=0) | Generate a maze |
| maze | Access the maze grid |
| maze_entry | Access entry coordinates |
| maze_exit | Access exit coordinates |
| shortest_path | Access the shortest path as a string or boolean |

#### Package Features

- Configurable maze dimensions.
- Perfect and imperfect maze generation.
- Configurable entry and exit coordinates.
- Reproducible maze generation using a seed.
- Random maze generation.
- Two-dimensional integer grid representation.
- Wall encoding.
- Built-in shortest path functionality.
- A 42 pattern inside the maze.

#### Integration Flow

```mermaid
flowchart TD
    A[Validated Configuration] --> B[Maze Loader]
    B --> C[External A-Maze-ing Package]
    C --> D{Generation Successful?}
    D -->|Yes| E[Generated Maze Grid]
    D -->|No| F[Handle Error]
    E --> G[Game Maze Representation]
    G --> H[Pac-Man Game]
```

#### Package Observations

- The package documentation and source code contain differences.
- The documentation describes a default maze size of 20x20.
- The actual constructor uses a default maze size of 15x15.
- The documentation includes an example using width and height arguments.
- The actual constructor uses the size argument.
- Integration must follow the actual package interface.
- Runtime behavior must be verified before implementation.

#### Research Tasks

- Inspect the maze generation algorithm.
- Understand the wall encoding system.
- Verify maze generation with perfect=False.
- Verify fixed and random seed behavior.
- Verify the coordinate system.
- Identify valid maze dimensions.
- Understand the effect of the 42 pattern.
- Determine valid player and ghost spawn positions.
- Verify the generated maze connectivity.
- Test package installation and execution.
- Handle generator failures without modifying the package.

#### Implementation Decision

- External package: mazegenerator v2.1.0.
- Package modification: Not allowed.
- Perfect maze generation: Disabled.
- Package location: Pending.
- Dependency management: Pending.
- Maze loader design: Pending.
- Maze data representation: Pending.
- Generator error handling: Pending.

### Highscore System

#### Subject Requirements

- Highscores must be stored persistently.
- The storage method can be defined by the team.
- The implementation must be documented in the README.
- Missing or invalid highscore files must be handled gracefully.
- Player names must contain a maximum of 10 characters.
- Only alphanumeric characters and spaces are allowed in player names.
- Scores must be non-negative integers.
- Only the top 10 highscores must be kept.
- Highscores must include player names and scores.
- Highscores must be loaded at game start.
- Highscores must be saved at game end.
- Players must be able to enter their names after winning or losing.
- Highscores must be displayed in the main menu.

#### Validation Rules

| Input | Expected Behavior |
|---|---|
| Valid player name | Accept |
| Name longer than 10 characters | Reject |
| Name containing special characters | Reject |
| Non-negative integer score | Accept |
| Negative score | Reject |
| Non-integer score | Reject |
| Missing highscore file | Handle gracefully |
| Invalid file format | Handle gracefully |
| More than 10 scores | Keep the top 10 scores |

#### Storage Candidates

| Method | Advantages | Status |
|---|---|---|
| JSON | Simple and readable | Pending |
| CSV | Lightweight and easy to process | Pending |
| SQLite | Structured and persistent | Pending |

#### Highscore Flow

```mermaid
flowchart TD
    A[Start Game Application] --> B[Load Highscores]
    B --> C[Main Menu]
    C --> D[Start Game]
    D --> E[Game Over or Victory]
    E --> F[Enter Player Name]
    F --> G{Valid Name?}
    G -->|No| F
    G -->|Yes| H[Add Player Score]
    H --> I[Sort Scores]
    I --> J[Keep Top 10]
    J --> K[Save Highscores]
    K --> C
```

#### Implementation Decision

- Storage method: Pending.
- Storage location: Pending.
- Data structure: Pending.
- Name validation method: Pending.
- Score sorting method: Pending.
- Equal score handling: Pending.
- File error handling: Pending.

### Level Structure

#### Subject Requirements

- Each level must contain a maze with walls and corridors.
- Mazes must be generated by the assigned A-Maze-ing package.
- The first level must use a fixed seed.
- Subsequent levels must use randomly generated mazes.
- Pacgums must be placed in most corridors.
- Four super-pacgums must be placed in the four corners.
- Four ghosts must be placed, one in each corner.
- The player must start in the middle of the maze.

#### Level Elements

| Element | Quantity | Initial Position |
|---|---|---|
| Player | 1 | Center |
| Ghosts | 4 | Four corners |
| Super-pacgums | 4 | Four corners |
| Pacgums | Configurable | Most corridors |
| Walls | Generated | Maze structure |
| Corridors | Generated | Maze structure |

#### Level Generation

| Level | Generation Method |
|---|---|
| Level 1 | Fixed seed |
| Level 2 and later | Random generation |

#### Initial Position Layout

```text
+-----------------------------------+
| G1 + S1                 G2 + S2   |
|                                   |
|                                   |
|                 P                 |
|                                   |
|                                   |
| G3 + S3                 G4 + S4   |
+-----------------------------------+

P  : Player
G  : Ghost
S  : Super-pacgum
```

#### Level Initialization Flow

![Level Structure](../assets/maze.svg)

- Yellow: Player.
- Colored ghosts: Initial ghost positions.
- Dashed circles: Super-pacgum positions.
- Small dots: Pacgums.
- Blue outlines: Maze walls.

This illustration represents the initial entity positions,
not the actual generated maze.

```mermaid
flowchart TD
    A[Initialize Level] --> B{First Level?}
    B -->|Yes| C[Use Fixed Seed]
    B -->|No| D[Use Random Seed]
    C --> E[Generate Maze]
    D --> E
    E --> F[Place Player]
    F --> G[Place Ghosts]
    G --> H[Place Super-pacgums]
    H --> I[Place Pacgums]
    I --> J[Level Ready]
```

#### Implementation Decision

- Maze dimensions: Pending.
- Maze representation: Pending.
- Spawn position calculation: Pending.
- Pacgum distribution method: Pending.
- Level initialization method: Pending.
- Random seed generation method: Pending.

### Player

#### Subject Requirements

- The player must move through corridors only.
- The player must not pass through walls.
- The player must move in four directions.
- Arrow keys or WASD must be supported.
- The player starts with 3 lives.
- Contact with a non-edible ghost causes the loss of one life.
- The player respawns in the middle of the maze after losing a life.
- The game ends when all lives are lost.
- The level is completed when all pacgums are eaten.
- The game is won when all levels are completed.
- Eating a pacgum increases the score.
- Eating a super-pacgum increases the score and temporarily makes ghosts edible.
- Eating an edible ghost increases the score.

#### Movement Controls

| Direction | Arrow Key | WASD |
|---|---|---|
| Up | Up Arrow | W |
| Down | Down Arrow | S |
| Left | Left Arrow | A |
| Right | Right Arrow | D |

#### Movement Rules

| Scenario | Expected Behavior |
|---|---|
| Open corridor | Allow movement |
| Wall | Block movement |
| Outside maze boundaries | Block movement |

#### Movement Illustration

![Player Movement](../assets/player.svg)

- Yellow: Player.
- Green arrows: Allowed movement directions.
- Blue cells: Walls.
- Dark cells: Walkable corridors.

#### Player Interactions

| Interaction | Result |
|---|---|
| Pacgum | Increase score |
| Super-pacgum | Increase score and make ghosts edible |
| Non-edible ghost | Lose one life |
| Edible ghost | Eat ghost and increase score |
| No remaining lives | Game over |
| All pacgums eaten | Level completed |
| All levels completed | Victory |

#### Movement Flow

```mermaid
flowchart TD
    A[Keyboard Input] --> B[Requested Direction]
    B --> C{Movement Allowed?}
    C -->|Yes| D[Update Player Position]
    C -->|No| E[Block Movement]
    D --> F[Check Interactions]
```

#### Life and Respawn Flow

```mermaid
flowchart TD
    A[Ghost Collision] --> B{Ghost Edible?}
    B -->|Yes| C[Eat Ghost]
    C --> D[Increase Score]
    B -->|No| E[Lose One Life]
    E --> F{Lives Remaining?}
    F -->|Yes| G[Respawn at Maze Center]
    F -->|No| H[Game Over]
```

#### Implementation Decision

- Player class structure: Pending.
- Position representation: Pending.
- Movement speed: Pending.
- Movement method: Pending.
- Keyboard control selection: Pending.
- Wall collision detection: Pending.
- Ghost collision detection: Pending.
- Respawn mechanism: Pending.

### Ghost AI

#### Subject Requirements

- Four ghosts must move autonomously through the maze.
- Ghosts must move through corridors only.
- Ghosts must chase the player when not edible.
- Ghosts must run away from the player when edible.
- Eaten ghosts must respawn in their original corners after a delay.
- The chase behavior can be defined by the team.

#### Ghost States

| State | Behavior |
|---|---|
| Chase | Move towards the player |
| Frightened | Move away from the player |
| Eaten | Wait for respawn |
| Respawn | Return to the original corner |

#### Ghost State Flow

```mermaid
stateDiagram-v2
    [*] --> Chase
    Chase --> Frightened: Super-pacgum eaten
    Frightened --> Chase: Power-up expires
    Frightened --> Eaten: Player eats ghost
    Eaten --> Respawn: Respawn timer expires
    Respawn --> Chase
```

#### Ghost Behavior Illustration

![Ghost Behavior](../assets/ghost.svg)

- Chase: Follow the player.
- Frightened: Escape from the player.
- Eaten / Respawn: Return to the original corner after a delay.

#### Movement Algorithm Candidates

| Algorithm | Description | Status |
|---|---|---|
| Random | Select a random valid direction | Pending |
| Distance-based | Select directions based on player distance | Pending |
| BFS | Find the shortest path through the maze | Pending |
| A* | Find a path using a heuristic | Pending |

#### Ghost Personality Candidates

| Ghost | Color | Classic Behavior |
|---|---|---|
| Blinky | Red | Direct pursuit |
| Pinky | Pink | Ambush the player |
| Inky | Cyan | Unpredictable movement |
| Clyde | Orange | Mixed behavior |

Individual ghost personalities are optional design candidates.

#### Research Tasks

- Understand autonomous movement.
- Research pathfinding algorithms.
- Compare chase strategies.
- Determine escape behavior.
- Determine ghost respawn behavior.
- Evaluate movement performance.

#### Implementation Decision

- Ghost class structure: Pending.
- Chase algorithm: Pending.
- Escape algorithm: Pending.
- Individual ghost personalities: Pending.
- Ghost movement speed: Pending.
- Edible state duration: Pending.
- Respawn delay: Pending.
- State transition rules: Pending.

### Pacgums and Super-pacgums

#### Subject Requirements

- Pacgums must be placed in most corridors.
- Super-pacgums must be placed in the four corners of the maze.
- Pacgums must be represented as small dots.
- Super-pacgums must be represented as larger dots.
- Eating a pacgum increases the score by X points.
- Eating a super-pacgum increases the score by Y points.
- Eating a super-pacgum temporarily makes ghosts edible.

#### Pacgum Types

| Property | Pacgum | Super-pacgum |
|---|---|---|
| Appearance | Small dot | Large dot |
| Quantity | Configurable | 4 |
| Location | Most corridors | Four corners |
| Suggested score | 10 | 50 |
| Special effect | None | Ghosts become edible |

#### Pacgum Illustration

![Pacgum Types](../assets/pacgum.svg)

- Pacgum: Increases the score.
- Super-pacgum: Increases the score and temporarily makes ghosts edible.

#### Collection Flow

```mermaid
flowchart TD
    A[Player Reaches Pacgum] --> B{Pacgum Type}
    B -->|Normal| C[Increase Score]
    B -->|Super| D[Increase Score]
    D --> E[Activate Power-up]
    E --> F[Ghosts Become Edible]
    C --> G[Remove Collected Pacgum]
    F --> G
```

#### Power-up Flow

```mermaid
stateDiagram-v2
    [*] --> Normal
    Normal --> Powered: Super-pacgum eaten
    Powered --> Normal: Power-up expires
```

#### Research Tasks

- Determine valid pacgum positions.
- Determine pacgum distribution rules.
- Determine how collected pacgums are removed.
- Determine power-up duration.
- Determine behavior when another super-pacgum is collected.
- Ensure all required pacgums are reachable.

#### Implementation Decision

- Pacgum data representation: Pending.
- Pacgum placement algorithm: Pending.
- Collection detection: Pending.
- Power-up duration: Pending.
- Power-up timer management: Pending.
- Power-up stacking behavior: Pending.

### Cheat Mode

#### Subject Requirements

- A cheat mode must be available.
- Cheat mode must facilitate peer evaluation.
- Reviewers must be able to test game features easily.
- Cheat mode features can be defined by the team.

#### Suggested Cheat Features

| Feature | Description | Status |
|---|---|---|
| Invincibility | Prevent the player from losing lives | Pending |
| Level Skip | Immediately complete the current level | Pending |
| Ghost Freeze | Stop ghost movement | Pending |
| Extra Lives | Increase the player's remaining lives | Pending |
| Increased Speed | Increase player movement speed | Pending |

#### Evaluation Scenarios

| Feature | Testing Purpose |
|---|---|
| Invincibility | Explore the maze without losing lives |
| Level Skip | Test level progression and victory |
| Ghost Freeze | Test player movement and pacgum collection |
| Extra Lives | Test the life and respawn systems |
| Increased Speed | Explore levels more quickly |

#### Cheat Mode Flow

```mermaid
flowchart TD
    A[Game Running] --> B{Cheat Mode Enabled?}
    B -->|No| C[Normal Gameplay]
    B -->|Yes| D[Enable Cheat Controls]
    D --> E[Select Cheat Feature]
    E --> F[Apply Cheat Effect]
    F --> G[Continue Gameplay]
```

#### Research Tasks

- Determine how cheat mode is activated.
- Select useful cheat features.
- Determine keyboard shortcuts.
- Determine how cheat mode status is displayed.
- Determine whether cheat scores should be saved.
- Ensure cheat mode does not break normal gameplay.

#### Implementation Decision

- Activation method: Pending.
- Available cheat features: Pending.
- Keyboard shortcuts: Pending.
- Cheat mode indicator: Pending.
- Highscore integration: Pending.

### Scoring System

#### Subject Requirements

- Eating a pacgum increases the score by X points.
- Eating a super-pacgum increases the score by Y points.
- Eating an edible ghost increases the score by Z points.
- The score must never decrease.
- The score must be preserved between levels.
- The final score must be displayed at game end.

#### Scoring Events

| Event | Score Change | Suggested Value |
|---|---|---|
| Eat pacgum | +X | 10 |
| Eat super-pacgum | +Y | 50 |
| Eat edible ghost | +Z | 200 |
| Lose a life | No change | 0 |
| Complete a level | Preserve score | 0 |

#### Configuration Parameters

| Parameter | Suggested Default |
|---|---|
| points_per_pacgum | 10 |
| points_per_super_pacgum | 50 |
| points_per_ghost | 200 |

#### Score Calculation

Total Score = (Pacgums × X) + (Super-pacgums × Y) + (Ghosts × Z)

#### Scoring Flow

```mermaid
flowchart TD
    A[Game Event] --> B{Event Type}
    B -->|Pacgum| C[Add X Points]
    B -->|Super-pacgum| D[Add Y Points]
    B -->|Edible Ghost| E[Add Z Points]
    B -->|Life Lost| F[Preserve Score]
    C --> G[Update Score]
    D --> G
    E --> G
    F --> G
    G --> H[Update HUD]
```

#### Implementation Decision

- Score management structure: Pending.
- Score update method: Pending.
- Score configuration values: Pending.
- HUD integration: Pending.
- Highscore integration: Pending.

### Game Progression

#### Subject Requirements

- The game must contain at least 10 levels.
- Each level must have a time limit.
- The timeout behavior can be defined by the team.
- Completing a level unlocks the next level.
- The player's score must be preserved between levels.
- The player's remaining lives must be preserved between levels.
- The game ends when all levels are completed.
- The game ends when all player lives are lost.
- The player must be able to pause and resume the game.
- The final score must be displayed after winning or losing.
- The player must be able to enter a name to save the highscore.
- The player must return to the main menu after the game ends.

#### Game States

| State | Description |
|---|---|
| Main Menu | Waiting for player selection |
| Playing | Active gameplay |
| Paused | Gameplay temporarily stopped |
| Level Completed | Current level successfully completed |
| Game Over | Game ended unsuccessfully |
| Victory | All levels completed |
| Highscore Entry | Waiting for player name |

#### Level Transition Rules

| Property | Behavior |
|---|---|
| Score | Preserved |
| Remaining lives | Preserved |
| Maze | Regenerated |
| Player position | Reset |
| Ghost positions | Reset |
| Pacgums | Regenerated |
| Level timer | Reset |
| Level number | Increased |

#### Game Progression Flow

```mermaid
flowchart TD
    A[Main Menu] --> B[Start Game]
    B --> C[Initialize Level]
    C --> D[Playing]
    D -->|Pause| E[Paused]
    E -->|Resume| D
    D -->|All Pacgums Eaten| F{Final Level?}
    F -->|No| G[Next Level]
    G --> C
    F -->|Yes| H[Victory]
    D -->|No Lives Remaining| I[Game Over]
    D -->|Time Expired| J[Apply Timeout Rule]
    H --> K[Display Final Score]
    I --> K
    K --> L[Enter Player Name]
    L --> M[Save Highscore]
    M --> A
```

#### Time Management

| Property | Value |
|---|---|
| Time limit | Configurable |
| Suggested default | 90 seconds |
| Timer reset | At each new level |
| Timer during pause | Proposed: Stop |
| Timeout behavior | Pending |

#### Timeout Behavior Candidates

| Behavior | Description | Status |
|---|---|---|
| Restart Level | Restart the current level | Pending |
| Lose a Life | Remove one player life | Pending |
| Game Over | End the current game | Pending |

#### Implementation Decision

- Total number of levels: Pending (minimum 10).
- Game state management: Pending.
- Level transition mechanism: Pending.
- Timer implementation: Pending.
- Timeout behavior: Pending.
- Pause and resume mechanism: Pending.

### User Interface

#### Subject Requirements

- The game must provide a main menu.
- The player must be able to view highscores.
- The game must provide controls and instructions.
- The HUD must always be visible during gameplay.
- The game must provide a pause menu.
- The game must provide a game over screen.
- The game must provide a victory screen.
- Players must be able to enter their names after winning or losing.

#### Main Menu

| Option | Description |
|---|---|
| Start Game | Start a new game |
| View Highscores | Display the top 10 scores |
| Instructions | Display game controls and rules |
| Exit | Close the application |

#### In-Game HUD

| Element | Description |
|---|---|
| Score | Current player score |
| Lives | Remaining player lives |
| Level | Current level number |
| Time | Remaining level time |

The HUD must remain visible during gameplay.

#### Pause Menu

| Option | Description |
|---|---|
| Resume | Continue the current game |
| Main Menu | Exit the current game and return to the main menu |

#### Game Over Screen

- Display the final score.
- Request the player's name.
- Save the highscore.

#### Victory Screen

- Display a congratulatory message.
- Display the final score.
- Request the player's name.
- Save the highscore.

#### Screen Navigation Flow

```mermaid
flowchart TD
    A[Main Menu] --> B[Start Game]
    A --> C[Highscores]
    A --> D[Instructions]
    A --> E[Exit]
    C --> A
    D --> A
    B --> F[Game Screen]
    F --> G[Pause Menu]
    G -->|Resume| F
    G -->|Main Menu| A
    F --> H[Game Over]
    F --> I[Victory]
    H --> J[Player Name Input]
    I --> J
    J --> K[Save Highscore]
    K --> A
```

#### Research Tasks

- Determine screen layout and dimensions.
- Design menu navigation.
- Determine HUD positioning.
- Determine text rendering methods.
- Determine player name input handling.
- Design consistent colors and visual elements.
- Verify graphical library compatibility.

#### Implementation Decision

- Visual theme: Pending.
- Window dimensions: Pending.
- Screen management: Pending.
- Menu navigation method: Pending.
- HUD layout: Pending.
- Font selection: Pending.
- Asset management: Pending.

### Project Packaging and Deployment

#### Subject Requirements

- The game must be packaged as a complete application.
- The game must be installable and launchable from a public gaming platform.
- The published build must be free and unlisted or private.
- The packaged game must be fully functional.
- The package must include minimal usage instructions.
- Instructions must explain controls, options and configuration.
- The Git repository must contain the complete source code.
- The packaging script or specification must be located at the repository root.
- The package must be reproducible during peer evaluation.

#### Packaging Tool Candidates

| Tool | Description | Status |
|---|---|---|
| PyInstaller | Package Python applications | Pending |
| Nuitka | Compile and package Python applications | Pending |
| cx_Freeze | Create standalone Python executables | Pending |

#### Deployment Platform Candidates

| Platform | Status |
|---|---|
| Itch.io | Pending |
| Steam | Pending |

#### Packaging Contents

- Game executable.
- Required dependencies.
- Graphical assets.
- Configuration files.
- Assigned maze generator package or its required runtime components.
- Usage instructions.

#### Packaging and Deployment Flow

```mermaid
flowchart TD
    A[Source Code] --> B[Packaging Tool]
    C[Dependencies] --> B
    D[Assets] --> B
    E[Configuration] --> B
    B --> F[Game Package]
    F --> G[Package Testing]
    G --> H[Gaming Platform]
    H --> I[Download and Install]
    I --> J[Launch Game]
```

#### Research Tasks

- Compare Python packaging tools.
- Verify graphical library compatibility.
- Verify external maze generator compatibility.
- Determine target operating systems.
- Research platform publishing requirements.
- Test installation in a clean environment.
- Verify package reproducibility.

#### Implementation Decision

- Packaging tool: Pending.
- Deployment platform: Pending.
- Target operating systems: Pending.
- Package structure: Pending.
- Packaging script: Pending.
- Build and release process: Pending.

### Project Management

#### Subject Requirements

- Use a structured project management approach.
- Provide evidence of project management activities.
- Maintain a dedicated project management directory.
- Document project analysis and technical decisions.
- Track planned and actual progress.
- Document team organization and responsibilities.
- Identify risks and possible mitigation strategies.
- Document acceptance tests and discovered bugs.
- Record blockers, conflicts and their resolutions.

#### Project Management Structure

| File | Purpose |
|---|---|
| 01_notes.md | Subject analysis, research and requirements |
| 02_design.md | Software architecture and technical design |
| 03_plan.md | Task distribution, timeline and progress tracking |
| 04_check.md | Testing, validation and acceptance criteria |

#### Team Organization

| Member | Login | Team |
|---|---|---|
| Yusuf Balkan | ybalkan | Ragnarok |
| Kerem Şener | ksener | Ragnarok |

#### Collaboration Principles

- Discuss technical decisions together.
- Distribute development tasks according to the project plan.
- Participate in development and testing.
- Review each other's implementations.
- Document important decisions and changes.
- Ensure both members understand the complete project.

#### Project Management Activities

- Subject analysis.
- Technical research.
- Software architecture design.
- Task distribution.
- Development planning.
- Progress tracking.
- Risk management.
- Testing and validation.
- Final review.

### README Requirements

#### General Rules

- The README.md file must be located at the repository root.
- The README must be written in English.
- The first line must follow the mandatory 42 format.
- The README must explain the project to unfamiliar readers.

#### Mandatory First Line

*This project has been created as part of the 42 curriculum by ybalkan, ksener.*

#### Required Sections

| Section | Purpose |
|---|---|
| Description | Project overview and objectives |
| Instructions | Installation and execution |
| Resources | References and AI usage |
| Configuration | Configuration structure and default values |
| Highscore | Highscore implementation and design choices |
| Maze Generation | Assigned A-Maze-ing package integration |
| Implementation | Technical implementation summary |
| General Software Architecture | Modules, classes and relationships |
| Project Management | Management overview and documentation link |

#### Implementation Decision

- Project management directory: project_management/
- Documentation format: Markdown.
- Version control: Git.
- README language: English.
- Task distribution: Pending.
- Development timeline: Pending.
- Technical decisions: Pending.

### Submission and Peer Review

#### Subject Requirements

- Submit the project through the Git repository.
- Only files inside the repository will be evaluated.
- Verify file and directory names before submission.
- Be prepared for possible code modifications during evaluation.
- Understand the implementation and its technical decisions.

#### Recode Scenarios

| Scenario | Description |
|---|---|
| Behavior Change | Modify an existing game mechanic |
| Code Modification | Write or rewrite a small piece of code |
| Feature Addition | Implement a simple additional feature |
| Display Modification | Change a graphical element |
| Data Structure Modification | Adapt a structure to store new information |

#### Submission Preparation

- Verify all mandatory requirements.
- Verify configuration handling.
- Verify assigned maze generator integration.
- Verify game mechanics.
- Verify highscore persistence.
- Verify cheat mode functionality.
- Verify graphical interface.
- Verify packaging and deployment.
- Verify Makefile commands.
- Verify Flake8 and Mypy compliance.
- Verify project management documentation.
- Verify README completeness.
- Verify repository contents.

#### Peer Review Preparation

- Understand the complete software architecture.
- Understand all modules and their responsibilities.
- Explain technical decisions and alternatives.
- Demonstrate all mandatory game features.
- Demonstrate configuration changes.
- Demonstrate package regeneration.
- Practice possible code modifications.

#### Implementation Decision

- Final acceptance tests: Pending.
- Submission verification: Pending.
- Peer review preparation: Pending.
- Recode practice: Pending.

## Possible Approaches

## Learning Notes