import json
import tempfile
import unittest
from pathlib import Path

from src.game.score import Score
from src.io.config import GameConfig, read_config, validate_config
from src.io.highscore import HighscoreManager
from src.models.direction import Direction
from src.models.maze import Maze
from src.models.player import Player


class ConfigurationTests(unittest.TestCase):
    """Test configuration parsing and fallback behavior."""

    def test_reads_hash_comments(self) -> None:
        """Ignore full-line comments before parsing JSON."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.json"
            path.write_text('# comment\n{"lives": 4}\n', encoding="utf-8")

            self.assertEqual(read_config(path), {"lives": 4})

    def test_invalid_values_use_defaults(self) -> None:
        """Replace an invalid value with its safe default."""
        config = validate_config({"lives": 0, "unknown": True})

        self.assertEqual(config.lives, GameConfig().lives)


class GameplayTests(unittest.TestCase):
    """Test core movement and scoring behavior."""

    def test_player_moves_only_through_open_corridors(self) -> None:
        """Allow connected-cell movement and block maze boundaries."""
        maze = Maze([[13, 7]])
        player = Player(0, 0)

        self.assertTrue(player.move(maze, Direction.EAST))
        self.assertEqual((player.x, player.y), (1, 0))
        self.assertFalse(player.move(maze, Direction.EAST))
        self.assertEqual((player.x, player.y), (1, 0))

    def test_score_adds_points_and_rejects_negative_ghost_count(self) -> None:
        """Keep valid score events and reject invalid negative counts."""
        score = Score(GameConfig())
        score.add("pacgum")
        score.add("super_pacgum", ghosts_eaten=1)

        self.assertEqual(score.total, 10 + 50 + 200)
        with self.assertRaises(ValueError):
            score.add(None, ghosts_eaten=-1)
        self.assertEqual(score.total, 260)


class HighscoreTests(unittest.TestCase):
    """Test highscore persistence and top-ten retention."""

    def test_saves_and_loads_only_top_ten_scores(self) -> None:
        """Persist ranked scores while discarding entries below the top ten."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scores.json"
            manager = HighscoreManager(str(path))

            for score in range(11):
                manager.add(f"Player{score}", score)

            loaded = HighscoreManager(str(path)).load()

            self.assertEqual(len(loaded), 10)
            self.assertEqual(loaded[0], ("Player10", 10))
            self.assertEqual(loaded[-1], ("Player1", 1))
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(saved[0]["score"], 10)


if __name__ == "__main__":
    unittest.main()
