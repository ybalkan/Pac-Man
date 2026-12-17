from typing import Literal

from src.io.config import GameConfig


class Score:
    """Track points earned during a game."""

    def __init__(self, config: GameConfig) -> None:
        """Initialize the score and configured point values."""
        self.total = 0
        self.points_per_pacgum = config.points_per_pacgum
        self.points_per_super_pacgum = config.points_per_super_pacgum
        self.points_per_ghost = config.points_per_ghost

    def add(
        self,
        collected: Literal["pacgum", "super_pacgum"] | None,
        ghosts_eaten: int = 0,
    ) -> None:
        """Add points for a collision result."""
        if (
            collected not in (None, "pacgum", "super_pacgum")
            or ghosts_eaten < 0
        ):
            raise ValueError("Invalid score event.")

        if collected == "pacgum":
            self.total += self.points_per_pacgum
        elif collected == "super_pacgum":
            self.total += self.points_per_super_pacgum

        self.total += ghosts_eaten * self.points_per_ghost
