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
    visited: dict[tuple[int, int], tuple[int, int] | None] = {
        start: None
    }
    while to_visit:
        current = to_visit.popleft()
        if current == target:
            break
        for neighbor in maze.get_accessible_neighbors(*current):
            pass
            if neighbor in visited:
                continue
            visited[neighbor] = current
            to_visit.append(neighbor)
    if target not in visited:
        return []
    path: list[tuple[int, int]] = []
    position: tuple[int, int] | None = target
    while position is not None:
        path.append(position)
        position = visited[position]
    path.reverse()
    raise NotImplementedError
