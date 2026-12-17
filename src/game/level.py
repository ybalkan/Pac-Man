from random import Random

from mazegenerator import MazeGenerator

from src.io.config import GameConfig
from src.models.ghost import Ghost
from src.models.maze import Maze
from src.models.player import Player


def _reachable_cells(
    maze: Maze, start: tuple[int, int]
) -> set[tuple[int, int]]:
    reachable = {start}
    pending = [start]

    while pending:
        position = pending.pop()
        for neighbor in maze.get_accessible_neighbors(*position):
            if neighbor not in reachable:
                reachable.add(neighbor)
                pending.append(neighbor)

    return reachable


class Level:
    """Represent one initialized game level."""

    def __init__(
        self,
        config: GameConfig,
        level_index: int = 0,
        lives: int | None = None,
    ) -> None:
        """Generate the maze and initialize its entities and collectibles."""
        if not 0 <= level_index < len(config.level):
            raise IndexError("Level index is outside the configured levels.")

        settings = config.level[level_index]
        seed = (config.seed or 42) if level_index == 0 else 0
        try:
            generator = MazeGenerator(
                size=(settings.width, settings.height),
                perfect=False,
                seed=seed,
            )
            self.maze = Maze(generator.maze)
        except (IndexError, TypeError, ValueError) as error:
            raise ValueError(
                f"Unable to generate maze for level {level_index + 1}."
            ) from error
        self.number = level_index + 1
        self.time_remaining = float(config.level_max_time)

        center = (self.maze.width // 2, self.maze.height // 2)
        open_cells = sorted(
            (x, y)
            for y in range(self.maze.height)
            for x in range(self.maze.width)
            if self.maze.get_accessible_neighbors(x, y)
        )
        if not open_cells:
            raise ValueError("Generated maze has no accessible cells.")

        player_position = min(
            open_cells,
            key=lambda cell: (
                abs(cell[0] - center[0]) + abs(cell[1] - center[1]),
                cell[1],
                cell[0],
            ),
        )
        reachable = _reachable_cells(self.maze, player_position)
        if len(reachable) < config.pacgum + 9:
            raise ValueError(
                "Generated maze has too few cells for entities and pacgums."
            )
        remaining = reachable - {player_position}
        corners = [
            (0, 0),
            (self.maze.width - 1, 0),
            (0, self.maze.height - 1),
            (self.maze.width - 1, self.maze.height - 1),
        ]

        ghost_positions: list[tuple[int, int]] = []
        for corner in corners:
            position = min(
                remaining,
                key=lambda cell: (
                    abs(cell[0] - corner[0]) + abs(cell[1] - corner[1]),
                    cell[1],
                    cell[0],
                ),
            )
            ghost_positions.append(position)
            remaining.remove(position)

        super_pacgums: set[tuple[int, int]] = set()
        for corner in corners:
            position = min(
                remaining,
                key=lambda cell: (
                    abs(cell[0] - corner[0]) + abs(cell[1] - corner[1]),
                    cell[1],
                    cell[0],
                ),
            )
            super_pacgums.add(position)
            remaining.remove(position)

        self.player = Player(
            *player_position,
            lives=config.lives if lives is None else lives,
        )
        self.ghosts = [Ghost(*position) for position in ghost_positions]
        self.super_pacgums = super_pacgums
        self.pacgums = set(
            Random(seed if level_index == 0 else None).sample(
                sorted(remaining), config.pacgum
            )
        )
