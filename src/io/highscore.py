import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError, field_validator


class HighscoreEntry(BaseModel):
    """Represent a player's highscore entry."""

    name: str = Field(
        min_length=1,
        max_length=10,
        pattern=r"^[a-zA-Z0-9 ]+$",
    )
    score: int = Field(ge=0, strict=True)

    @field_validator("name")
    @classmethod
    def require_alphanumeric(cls, name: str) -> str:
        """Require at least one alphanumeric character in the name."""
        if not any(character.isalnum() for character in name):
            raise ValueError("Name must contain an alphanumeric character.")
        return name


class HighscoreManager:
    """Manage persistent player highscores."""

    def __init__(self, filename: str) -> None:
        """Initialize the highscore manager."""
        self.path = Path(filename)
        self.scores: list[HighscoreEntry] = []

    def load(self) -> list[tuple[str, int]]:
        """Load valid highscore rows from the file."""
        self.scores = []
        try:
            with self.path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return []
        except (json.JSONDecodeError, RecursionError):
            print(f"Warning: Invalid highscore JSON in '{self.path}'.")
            return []
        except UnicodeError as error:
            print(
                f"Warning: Cannot decode highscore file '{self.path}': "
                f"{error}"
            )
            return []
        except OSError as error:
            print(
                f"Warning: Cannot read highscore file '{self.path}': "
                f"{error}"
            )
            return []

        if not isinstance(data, list):
            print(f"Warning: Invalid highscore data in '{self.path}'.")
            return []

        for row in data:
            try:
                self.scores.append(HighscoreEntry.model_validate(row))
            except ValidationError:
                print("Warning: Skipping an invalid highscore entry.")

        self._sort()
        return [(entry.name, entry.score) for entry in self.scores]

    def add(self, name: str, score: int) -> None:
        """Add a validated score and persist the top 10."""
        try:
            entry = HighscoreEntry(name=name, score=score)
        except ValidationError:
            print("Warning: Invalid highscore entry; score was not saved.")
            return

        self.scores.append(entry)
        self._sort()
        self.save()

    def save(self) -> None:
        """Save the current top 10 highscores as JSON."""
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("w", encoding="utf-8") as file:
                json.dump(
                    [entry.model_dump() for entry in self.scores],
                    file,
                    indent=2,
                )
                file.write("\n")
        except OSError as error:
            print(
                f"Warning: Cannot save highscore file '{self.path}': "
                f"{error}"
            )

    def _sort(self) -> None:
        """Sort scores from highest to lowest and keep only the top 10."""
        self.scores.sort(key=lambda entry: entry.score, reverse=True)
        del self.scores[10:]
