import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

class LevelConfig(BaseModel):
    """Represent the configuration of a game level."""