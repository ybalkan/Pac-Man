import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError


class HighscoreEntry(BaseModel):
    """Represent a player's highscore entry."""

    name: str = Field(
        min_length=1,
        max_length=10,
        pattern=r"^[a-zA-Z0-9 ]+$"
    )
    score: int = Field(ge=0, strict=True)


class HighscoreManager:
    """Manage persistent player highscores."""

    def __init__(self, filename: str) -> None:
        """Initialize the highscore manager."""
        self.path = Path(filename)
        self.scores: list[HighscoreEntry] = []

    def load(self) -> None:
        """Load and validate highscores from the file."""
        self.scores = []
        try:
            with self.path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except (OSError, ValueError):
            print("Warning: Cannot load highscore file.")
            return
        if not isinstance(data, list):
            print("Warning: Invalid highscore file structure.")
            return