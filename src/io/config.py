import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError


class LevelConfig(BaseModel):
    """Represent the configuration of a game level."""

    width: int = Field(default=20, ge=9, le=50)
    height: int = Field(default=20, ge=7, le=50)


class GameConfig(BaseModel):
    """Represent the main game configuration."""

    highscore_filename: str = Field(
        default="highscores.json", min_length=1, pattern=r"^[^\x00]+$"
    )
    lives: int = Field(default=3, ge=1)
    pacgum: int = Field(default=42, ge=1)
    points_per_pacgum: int = Field(default=10, ge=0)
    points_per_super_pacgum: int = Field(default=50, ge=0)
    points_per_ghost: int = Field(default=200, ge=0)
    seed: int = Field(default=42, ge=0)
    level_max_time: int = Field(default=90, ge=1, le=86400)
    level: list[LevelConfig] = Field(
        default_factory=lambda: [
            LevelConfig(width=i, height=i)
            for i in range(20, 30)
        ],
        min_length=10
    )


def read_config(path: Path) -> dict[str, object]:
    """Read the JSON configuration file."""
    with path.open("r", encoding="utf-8") as file:
        content = file.read()

    lines = content.splitlines()
    lines = [line for line in lines if not line.lstrip().startswith("#")]

    data = json.loads("\n".join(lines))

    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object.")

    return data


def validate_config(data: dict[str, object]) -> GameConfig:
    """Validate configuration and replace invalid values."""
    data = data.copy()

    for key in GameConfig.model_fields:
        if key not in data:
            print(f"Warning: Missing '{key}'. Using default value.")

    levels = data.get("level")

    if isinstance(levels, list):
        for index, level in enumerate(levels):
            if not isinstance(level, dict):
                continue

            for key in LevelConfig.model_fields:
                if key not in level:
                    print(
                        f"Warning: Missing '{key}' in level {index + 1}."
                        " Using default value."
                    )

    while True:
        try:
            return GameConfig.model_validate(data)
        except ValidationError as error:
            for issue in error.errors():
                key = str(issue["loc"][0])
                print(f"Warning: Invalid '{key}'. Using default value.")
                data.pop(key, None)


def load_config(filename: str) -> GameConfig:
    """Load and validate the game configuration."""
    path = Path(filename)

    if path.suffix.lower() != ".json":
        raise ValueError("Configuration file must be a JSON file.")

    try:
        data = read_config(path)
    except FileNotFoundError:
        raise ValueError(f"Configuration file not found: {filename}") from None
    except (json.JSONDecodeError, RecursionError):
        raise ValueError("Invalid JSON configuration.") from None
    except (OSError, UnicodeError):
        raise ValueError("Cannot read configuration file.") from None

    config = validate_config(data)
    try:
        if Path(config.highscore_filename).resolve() == path.resolve():
            print("Warning: Score path matches configuration. Using fallback.")
            config.highscore_filename = str(path.with_suffix(".scores.json"))
    except (OSError, RuntimeError):
        raise ValueError("Invalid highscore path.") from None
    return config
