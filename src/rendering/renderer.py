from collections.abc import Callable, Sequence
from time import perf_counter, sleep

import pygame

from src.game.engine import GameEngine, GameState
from src.io.config import GameConfig
from src.models.direction import Direction
from src.models.ghost import GhostState
from src.rendering.hud import HUD
from src.rendering.menu import Menu


class Renderer:
    """Run the graphical interface and forward input to the game engine."""

    WIDTH = 1000
    HEIGHT = 800
    BACKGROUND = (8, 12, 24)
    WALL = (65, 130, 255)
    YELLOW = (255, 220, 40)
    PACGUM = (255, 230, 160)
    GHOST_COLORS = (
        (255, 75, 95),
        (255, 150, 210),
        (70, 220, 230),
        (255, 175, 65),
    )

    def __init__(
        self,
        config: GameConfig,
        load_highscores: Callable[[], Sequence[tuple[str, int]]],
        save_highscore: Callable[[str, int], None],
    ) -> None:
        """Initialize the renderer and highscore callbacks."""
        self.config = config
        self.load_highscores = load_highscores
        self.save_highscore = save_highscore

    def run(self) -> None:
        """Run the main menu and game until the user exits."""
        pygame.init()
        try:
            self._run()
        finally:
            pygame.quit()

    def _run(self) -> None:
        """Dispatch events and redraw the active page until exit."""
        pygame.display.set_caption("Pac-Man")
        screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        menu = Menu()
        hud = HUD()
        page = "main"
        selected = 0
        engine: GameEngine | None = None
        name = ""
        scores = list(self.load_highscores())
        running = True
        last_time = perf_counter()

        while running:
            frame_start = perf_counter()
            delta_time = frame_start - last_time
            last_time = frame_start
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if page == "main":
                        selected = self._move_selection(
                            event.key, selected, 4
                        )
                        if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                            if selected == 0:
                                engine = GameEngine(self.config)
                                page = "game"
                            elif selected == 1:
                                scores = list(self.load_highscores())
                                page = "highscores"
                            elif selected == 2:
                                page = "instructions"
                            else:
                                running = False
                    elif page in ("highscores", "instructions"):
                        if event.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                            page = "main"
                    elif page == "game" and engine is not None:
                        if event.key in (pygame.K_ESCAPE, pygame.K_p):
                            engine.pause()
                            page = "pause"
                            selected = 0
                        elif event.key == pygame.K_F1:
                            engine.skip_level()
                        else:
                            direction = self._direction(event.key)
                            if direction is not None:
                                engine.move_player(direction)
                    elif page == "pause" and engine is not None:
                        selected = self._move_selection(
                            event.key, selected, 2
                        )
                        if event.key == pygame.K_ESCAPE:
                            engine.resume()
                            page = "game"
                        elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                            if selected == 0:
                                engine.resume()
                                page = "game"
                            else:
                                engine = None
                                page = "main"
                    elif page == "ending" and engine is not None:
                        if event.key == pygame.K_BACKSPACE:
                            name = name[:-1]
                        elif event.key == pygame.K_RETURN and name.strip():
                            self.save_highscore(name, engine.score.total)
                            scores = list(self.load_highscores())
                            engine = None
                            page = "main"
                            selected = 0
                        elif (
                            len(name) < 10
                            and event.unicode.isascii()
                            and (
                                event.unicode.isalnum()
                                or event.unicode == " "
                            )
                        ):
                            name += event.unicode

            if page == "game" and engine is not None:
                engine.update(delta_time)
                if engine.state in (GameState.GAME_OVER, GameState.VICTORY):
                    page = "ending"
                    name = ""

            if page == "main":
                menu.draw_main(screen, selected)
            elif page == "highscores":
                menu.draw_highscores(screen, scores)
            elif page == "instructions":
                menu.draw_instructions(screen)
            elif page == "pause":
                menu.draw_pause(screen, selected)
            elif page == "ending" and engine is not None:
                menu.draw_ending(
                    screen,
                    engine.state == GameState.VICTORY,
                    engine.score.total,
                    name,
                )
            elif page == "game" and engine is not None:
                self._draw_game(screen, engine, hud)
            pygame.display.flip()
            sleep(max(0.0, 1 / 60 - (perf_counter() - frame_start)))

    def _draw_game(
        self,
        surface: pygame.Surface,
        engine: GameEngine,
        hud: HUD,
    ) -> None:
        """Draw the maze, characters and status panel."""
        surface.fill(self.BACKGROUND)
        maze = engine.level.maze
        cell = max(1, min(24, (self.HEIGHT - 100) // maze.height,
                          (self.WIDTH - 300) // maze.width))
        origin_x, origin_y = 24, 72

        for y, row in enumerate(maze.grid):
            for x, walls in enumerate(row):
                left = origin_x + x * cell
                top = origin_y + y * cell
                center = (left + cell // 2, top + cell // 2)
                if (x, y) in engine.level.pacgums:
                    pygame.draw.circle(
                        surface, self.PACGUM, center, max(2, cell // 9)
                    )
                if (x, y) in engine.level.super_pacgums:
                    pygame.draw.circle(
                        surface, self.YELLOW, center, max(4, cell // 4)
                    )
                edges = (
                    (Direction.NORTH, (left, top), (left + cell, top)),
                    (Direction.EAST, (left + cell, top),
                     (left + cell, top + cell)),
                    (Direction.SOUTH, (left, top + cell),
                     (left + cell, top + cell)),
                    (Direction.WEST, (left, top), (left, top + cell)),
                )
                for direction, start, end in edges:
                    if walls & direction.value:
                        pygame.draw.line(surface, self.WALL, start, end, 2)

        player = engine.level.player
        player_center = (
            origin_x + player.x * cell + cell // 2,
            origin_y + player.y * cell + cell // 2,
        )
        pygame.draw.circle(
            surface, self.YELLOW, player_center, max(5, cell * 2 // 5)
        )

        for index, ghost in enumerate(engine.level.ghosts):
            if ghost.state == GhostState.EATEN:
                continue
            center = (
                origin_x + ghost.x * cell + cell // 2,
                origin_y + ghost.y * cell + cell // 2,
            )
            color = (
                (65, 100, 255)
                if ghost.state == GhostState.EAT
                else self.GHOST_COLORS[index % len(self.GHOST_COLORS)]
            )
            pygame.draw.circle(surface, color, center, max(5, cell * 2 // 5))

        hud.draw(surface, engine, self.WIDTH - 250, 120)
        hint = hud.small_font.render(
            "WASD / Arrows   P: Pause   F1: Skip",
            True,
            (150, 160, 180),
        )
        surface.blit(hint, (self.WIDTH - 290, 360))

    @staticmethod
    def _move_selection(key: int, selected: int, count: int) -> int:
        """Return the wrapped menu index for a navigation key."""
        if key in (pygame.K_UP, pygame.K_w):
            return (selected - 1) % count
        if key in (pygame.K_DOWN, pygame.K_s):
            return (selected + 1) % count
        return selected

    @staticmethod
    def _direction(key: int) -> Direction | None:
        """Translate a movement key into a direction if applicable."""
        return {
            pygame.K_UP: Direction.NORTH,
            pygame.K_w: Direction.NORTH,
            pygame.K_RIGHT: Direction.EAST,
            pygame.K_d: Direction.EAST,
            pygame.K_DOWN: Direction.SOUTH,
            pygame.K_s: Direction.SOUTH,
            pygame.K_LEFT: Direction.WEST,
            pygame.K_a: Direction.WEST,
        }.get(key)
