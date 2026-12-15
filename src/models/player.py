from src.models.direction import Direction
from src.models.maze import Maze


class Player:
    """Represent the Pac-Man player."""

    def __init__(self, x: int, y: int, lives: int = 3) -> None:
        """Initialize the player with a position and lives."""
        self.x = x
        self.y = y
        self.spawn_x = x
        self.spawn_y = y
        self.lives = lives
        self.direction: Direction | None = None

    def move(self, maze: Maze, direction: Direction) -> bool:
        """Move the player if the requested direction is accessible."""
        if not maze.can_move(self.x, self.y, direction):
            return False

        self.x += direction.dx
        self.y += direction.dy
        self.direction = direction

        return True

    def lose_life(self) -> None:
        """Decrease the player's remaining lives."""
        if self.lives > 0:
            self.lives -= 1

    def respawn(self) -> None:
        """Reset the player to the spawn position."""
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = None

    def is_alive(self) -> bool:
        """Check whether the player has remaining lives."""
        return self.lives > 0
