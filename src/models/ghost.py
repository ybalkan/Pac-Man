from enum import Enum

from src.models.direction import Direction
from src.models.maze import Maze


class GhostState(Enum):
    """Represent the possible states of a ghost."""

    NORMAL = 1
    EAT = 2
    EATEN = 3


class Ghost:
    """Represent a ghost in the Pac-Man game."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize the ghost with a spawn position."""
        self.x = x
        self.y = y
        self.spawn_x = x
        self.spawn_y = y
        self.direction: Direction | None = None
        self.state: GhostState = GhostState.NORMAL

    def move(self, maze: Maze, direction: Direction) -> bool:
        """Move the ghost in the requested direction."""
        if self.state == GhostState.EATEN:
            return False
        if not maze.can_move(self.x, self.y, direction):
            return False
        self.x += direction.dx
        self.y += direction.dy
        self.direction = direction

        return True

    def make_eat(self) -> None:
        """Allow the player to eat the ghost."""
        if self.state == GhostState.EATEN:
            return
        self.state = GhostState.EAT

    def make_normal(self) -> None:
        """Return the ghost to its normal state."""
        if self.state == GhostState.EATEN:
            return
        self.state = GhostState.NORMAL

    def make_eaten(self) -> None:
        """Mark the ghost as eaten."""
        if self.state != GhostState.EAT:
            return
        self.state = GhostState.EATEN

    def respawn(self) -> None:
        """Reset the ghost to its spawn position."""
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = None
        self.state = GhostState.NORMAL
