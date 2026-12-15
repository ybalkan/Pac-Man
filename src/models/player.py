from src.models.direction import Direction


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