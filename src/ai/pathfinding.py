from collections import deque

from src.models.direction import Direction
from src.models.maze import Maze


def bfs(
    maze: Maze,
    start: tuple[int, int],
    target: tuple[int, int]
) -> list[tuple[int, int]]:
    """Find the shortest path between two positions."""
    if not maze.in_bounds(*start):
        return []
    if not maze.in_bounds(*target):
        return []
    if start == target:
        return [start]
    to_visit: deque[tuple[int, int]] = deque([start])
    came_from: dict[tuple[int, int], tuple[int, int] | None] = {
        start: None
    }
    raise NotImplementedError
