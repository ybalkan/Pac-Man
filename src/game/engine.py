from enum import Enum

class GameState(Enum):
    """Represent the active game state."""

    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3
    VICTORY = 4


