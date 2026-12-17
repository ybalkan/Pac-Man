from math import ceil

import pygame

from src.game.engine import GameEngine


class HUD:
    """Draw the score, lives, level, and remaining time."""

    def __init__(self) -> None:
        """Create the HUD font."""
        self.font = pygame.font.Font(None, 32)
        self.small_font = pygame.font.Font(None, 24)

    def draw(
        self,
        surface: pygame.Surface,
        engine: GameEngine,
        x: int,
        y: int,
    ) -> None:
        """Draw current gameplay information at the given position."""
        pygame.draw.rect(
            surface, (20, 26, 48), (x, y, 230, 220), border_radius=12
        )
        items = (
            ("SCORE", str(engine.score.total)),
            ("LIVES", str(engine.level.player.lives)),
            ("LEVEL", str(engine.level.number)),
            ("TIME", f"{ceil(engine.level.time_remaining)}s"),
        )
        for index, (label, value) in enumerate(items):
            item_y = y + 22 + index * 46
            surface.blit(
                self.small_font.render(label, True, (150, 160, 180)),
                (x + 18, item_y),
            )
            surface.blit(
                self.font.render(value, True, (255, 220, 40)),
                (x + 130, item_y - 4),
            )
