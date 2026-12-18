from enum import Enum

from src.ai.pathfinding import chase, flee
from src.game.collision import resolve_collisions
from src.game.level import Level
from src.game.score import Score
from src.io.config import GameConfig
from src.models.direction import Direction
from src.models.ghost import Ghost, GhostState


class GameState(Enum):
    """Represent the active game state."""

    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3
    VICTORY = 4


class GameEngine:
    """Coordinate gameplay, level progression, and game state."""

    GHOST_INTERVAL = 0.35
    POWER_DURATION = 10.0
    GHOST_RESPAWN_DELAY = 5.0

    def __init__(self, config: GameConfig) -> None:
        """Start a new game using the supplied configuration."""
        self.config = config
        self.level_index = 0
        self.level = Level(config)
        self.score = Score(config)
        self.state = GameState.PLAYING
        self._ghost_timer = 0.0
        self._power_timer = 0.0
        self._respawn_timers: dict[Ghost, float] = {}

    def move_player(self, direction: Direction) -> bool:
        """Move the player and resolve any resulting collisions."""
        if self.state != GameState.PLAYING:
            return False
        moved = self.level.player.move(self.level.maze, direction)
        if moved:
            self._resolve_collisions()
        return moved

    def update(self, delta_time: float) -> None:
        """Advance timers and move autonomous ghosts."""
        if delta_time < 0:
            raise ValueError("Delta time cannot be negative.")
        if self.state != GameState.PLAYING:
            return

        self.level.time_remaining = max(
            0.0, self.level.time_remaining - delta_time
        )
        if self.level.time_remaining == 0:
            self.state = GameState.GAME_OVER
            return

        self._update_timers(delta_time)
        self._ghost_timer += delta_time
        if self._ghost_timer >= self.GHOST_INTERVAL:
            self._ghost_timer %= self.GHOST_INTERVAL
            self._move_ghosts()
            self._resolve_collisions()

    def pause(self) -> None:
        """Pause active gameplay."""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED

    def resume(self) -> None:
        """Resume paused gameplay."""
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def new_game(self) -> None:
        """Reset the score and start again from the first level."""
        self.level_index = 0
        self.level = Level(self.config)
        self.score = Score(self.config)
        self.state = GameState.PLAYING
        self._reset_timers()

    def skip_level(self) -> None:
        """Advance one level for testing."""
        if self.state == GameState.PLAYING:
            self._advance_level()

    def _resolve_collisions(self) -> None:
        """Apply contact results and check for the end of the level."""
        collected, ghosts_eaten, life_lost = resolve_collisions(self.level)
        self.score.add(collected, ghosts_eaten)

        if collected == "super_pacgum":
            self._power_timer = self.POWER_DURATION
        if life_lost and not self.level.player.is_alive():
            self.state = GameState.GAME_OVER
        elif not self.level.pacgums and not self.level.super_pacgums:
            self._advance_level()

    def _move_ghosts(self) -> None:
        """Advance active ghosts according to their current states."""
        player_position = (self.level.player.x, self.level.player.y)
        for ghost in self.level.ghosts:
            if ghost.state == GhostState.EATEN:
                continue
            start = (ghost.x, ghost.y)
            direction = (
                flee(self.level.maze, start, player_position)
                if ghost.state == GhostState.EAT
                else chase(self.level.maze, start, player_position)
            )
            if direction is not None:
                ghost.move(self.level.maze, direction)

    def _update_timers(self, delta_time: float) -> None:
        """Advance power and respawn timers by elapsed seconds."""
        if self._power_timer > 0:
            self._power_timer = max(0.0, self._power_timer - delta_time)
            if self._power_timer == 0:
                for ghost in self.level.ghosts:
                    ghost.make_normal()

        for ghost in self.level.ghosts:
            if ghost.state != GhostState.EATEN:
                continue
            remaining = self._respawn_timers.get(
                ghost, self.GHOST_RESPAWN_DELAY
            ) - delta_time
            if remaining <= 0:
                ghost.respawn()
                self._respawn_timers.pop(ghost, None)
            else:
                self._respawn_timers[ghost] = remaining

    def _advance_level(self) -> None:
        """Carry lives and score forward or declare victory."""
        if self.level_index + 1 >= len(self.config.level):
            self.state = GameState.VICTORY
            return

        self.level_index += 1
        self.level = Level(
            self.config, self.level_index, self.level.player.lives
        )
        self._reset_timers()

    def _reset_timers(self) -> None:
        """Clear transient timers for a fresh level."""
        self._ghost_timer = 0.0
        self._power_timer = 0.0
        self._respawn_timers.clear()
