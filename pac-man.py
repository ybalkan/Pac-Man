import argparse
import sys

import pygame

from src.io.config import load_config
from src.io.highscore import HighscoreManager
from src.rendering.renderer import Renderer


def main(argv: list[str] | None = None) -> int:
    """Load configuration and run the Pac-Man game."""
    parser = argparse.ArgumentParser(description="Play Pac-Man.")
    parser.add_argument("config", help="path to the JSON configuration file")
    args = parser.parse_args(argv)

    try:
        config = load_config(args.config)
    except ValueError as error:
        parser.error(str(error))

    highscores = HighscoreManager(config.highscore_filename)
    renderer = Renderer(config, highscores.load, highscores.add)
    try:
        renderer.run()
    except (OSError, ValueError, pygame.error) as error:
        print(f"Unable to run Pac-Man: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
