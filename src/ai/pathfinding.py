from collections import deque

from src.models.maze import Maze
from src.models.direction import Direction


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
    return path


def chase(
    maze: Maze,
    start: tuple[int, int],
    target: tuple[int, int]
) -> Direction | None:
    """Find the next direction to chase the target."""
    path = bfs(maze, start, target)
    if len(path) < 2:
        return None
    next_x, next_y = path[1]
    dx = next_x - start[0]
    dy = next_y - start[1]
    for drt in Direction:
        if drt.delta == (dx, dy):
            return drt
    return None


def flee(
    maze: Maze,
    start: tuple[int, int],
    target: tuple[int, int]
) -> Direction | None:
    """Find the next direction to move away from the target."""
    if not maze.in_bounds(*start):
        return None
    if not maze.in_bounds(*target):
        return None
    best_direction: Direction | None = None
    best_distance = -1
    for drt in Direction:
        if not maze.can_move(*start, drt):
            continue
        next_x = start[0] + drt.dx
        next_y = start[1] + drt.dy
        path = bfs(maze, (next_x, next_y), target)
        if not path:
            continue
        distance = len(path) - 1
        if distance > best_distance:
            best_distance = distance
            best_direction = drt
        raise NotImplementedError
