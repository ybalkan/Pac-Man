from random import Random

from mazegen import MazeGenerator

from src.io.config import GameConfig
from src.models.ghost import Ghost
from src.models.maze import Maze
from src.models.player import Player


def _reachable_cells(
    maze: Maze, start: tuple[int, int]
) -> set[tuple[int, int]]:
    """Collect all positions connected to the starting cell."""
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
        seed = config.seed if level_index == 0 else None
        try:
            generator = MazeGenerator(
                width=settings.width,
                height=settings.height,
                entry=(0, 0),
                exit=(settings.height - 1, settings.width - 1),
                perfect=False,
                seed=seed,
            )
            self.maze = Maze(generator.generate().grid)
        except Exception as error:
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
        corners = [
            (0, 0),
            (self.maze.width - 1, 0),
            (0, self.maze.height - 1),
            (self.maze.width - 1, self.maze.height - 1),
        ]

        if not reachable.issuperset(corners):
            raise ValueError("Generated maze has unreachable corners.")
        remaining = reachable.difference(corners, {player_position})
        if not remaining:
            raise ValueError("Generated maze has no room for pacgums.")
        minimum = len(reachable) // 2 + 1
        count = min(len(remaining), max(config.pacgum, minimum))
        if count != config.pacgum:
            print(f"Adjusted pacgum count to {count} for this maze.")

        self.player = Player(
            *player_position,
            lives=config.lives if lives is None else lives,
        )
        self.ghosts = [Ghost(*position) for position in corners]
        self.super_pacgums = set(corners)
        self.pacgums = set(Random(seed).sample(sorted(remaining), count))
