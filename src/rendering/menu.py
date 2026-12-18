from collections.abc import Sequence

import pygame


class Menu:
    """Draw the game's menus and end screens."""

    BACKGROUND = (10, 14, 30)
    YELLOW = (255, 220, 40)
    WHITE = (240, 240, 245)
    MUTED = (150, 160, 180)

    def __init__(self) -> None:
        """Create menu fonts."""
        self.title_font = pygame.font.Font(None, 72)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 26)

    def draw_main(self, surface: pygame.Surface, selected: int) -> None:
        """Draw the main menu."""
        self._background(surface, "PAC-MAN", "GHOSTS! MORE GHOSTS!")
        self._options(
            surface,
            ("Start Game", "Highscores", "Instructions", "Exit"),
            selected,
        )

    def draw_pause(self, surface: pygame.Surface, selected: int) -> None:
        """Draw the pause menu."""
        self._background(surface, "PAUSED", "Game paused")
        self._options(surface, ("Resume", "Main Menu"), selected)

    def draw_highscores(
        self,
        surface: pygame.Surface,
        scores: Sequence[tuple[str, int]],
    ) -> None:
        """Draw the top 10 highscores."""
        self._background(surface, "HIGHSCORES", "Top 10")
        for index, (name, score) in enumerate(scores[:10]):
            self._center(
                surface,
                f"{index + 1:>2}. {name:<10} {score:>8}",
                self.font,
                self.WHITE,
                surface.get_height() // 2 - 150 + index * 38,
            )
        if not scores:
            self._center(
                surface, "No scores yet", self.font, self.MUTED,
                surface.get_height() // 2,
            )
        self._footer(surface, "Press Esc to return")

    def draw_instructions(self, surface: pygame.Surface) -> None:
        """Draw controls and game instructions."""
        self._background(surface, "HOW TO PLAY", "Collect dots. Avoid ghosts.")
        lines = (
            "Move: Arrow keys or WASD",
            "Pause: P or Escape",
            "Cheat: F1 skips the current level",
            "Super-pacgums make ghosts edible",
            "Press Esc to return",
        )
        for index, line in enumerate(lines):
            self._center(
                surface,
                line,
                self.font,
                self.WHITE,
                surface.get_height() // 2 - 90 + index * 48,
            )

    def draw_ending(
        self,
        surface: pygame.Surface,
        victory: bool,
        score: int,
        name: str,
    ) -> None:
        """Draw the victory or game-over name-entry screen."""
        title = "YOU WIN!" if victory else "GAME OVER"
        self._background(surface, title, f"Final score: {score}")
        self._center(
            surface, "Enter your name (10 characters max)",
            self.font, self.WHITE, surface.get_height() // 2 - 20,
        )
        self._center(
            surface, f"> {name}", self.font, self.YELLOW,
            surface.get_height() // 2 + 35,
        )
        self._footer(surface, "Press Enter to save and return")

    def _background(
        self, surface: pygame.Surface, title: str, subtitle: str
    ) -> None:
        """Draw the common title and subtitle."""
        surface.fill(self.BACKGROUND)
        self._center(surface, title, self.title_font, self.YELLOW, 150)
        self._center(surface, subtitle, self.small_font, self.MUTED, 205)
        pygame.draw.line(
            surface, (45, 55, 85), (surface.get_width() // 4, 235),
            (surface.get_width() * 3 // 4, 235), 2,
        )

    def _options(
        self,
        surface: pygame.Surface,
        options: Sequence[str],
        selected: int,
    ) -> None:
        """Highlight the selected menu option."""
        center_x = surface.get_width() // 2
        top = surface.get_height() // 2 - len(options) * 28
        for index, option in enumerate(options):
            y = top + index * 58
            color = self.YELLOW if index == selected else self.WHITE
            text = self.font.render(option, True, color)
            surface.blit(text, text.get_rect(center=(center_x, y)))
        self._footer(surface, "Use arrows/WASD and Enter")

    def _footer(self, surface: pygame.Surface, text: str) -> None:
        """Draw the navigation hint below the menu."""
        self._center(
            surface,
            text,
            self.small_font,
            self.MUTED,
            surface.get_height() - 42,
        )

    @staticmethod
    def _center(
        surface: pygame.Surface,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        y: int,
    ) -> None:
        """Align a line of text around the horizontal midpoint."""
        rendered = font.render(text, True, color)
        rect = rendered.get_rect(
            center=(surface.get_width() // 2, y)
        )
        surface.blit(rendered, rect)
