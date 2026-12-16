import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

class LevelConfig(BaseModel):
    """Represent the configuration of a game level."""

    width: int = Field(default=20, ge=1)
    height: int = Field(default=20, ge=1)

class GameConfig(BaseModel):
    """Represent the main game configuration."""
