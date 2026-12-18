from typing import Literal

from src.game.level import Level
from src.models.ghost import GhostState


def resolve_collisions(
    level: Level,
) -> tuple[Literal["pacgum", "super_pacgum"] | None, int, bool]:
    """Collect items and resolve player-ghost contact for the current cell."""
    player = level.player
    position = (player.x, player.y)
    collected: Literal["pacgum", "super_pacgum"] | None = None

    if position in level.pacgums:
        level.pacgums.remove(position)
        collected = "pacgum"
    elif position in level.super_pacgums:
        level.super_pacgums.remove(position)
        collected = "super_pacgum"
        for ghost in level.ghosts:
            ghost.make_eat()

    ghosts_eaten = 0
    life_lost = False
    for ghost in level.ghosts:
        if (ghost.x, ghost.y) != position:
            continue
        if ghost.state == GhostState.EAT:
            ghost.make_eaten()
            ghosts_eaten += 1
        elif ghost.state == GhostState.NORMAL:
            life_lost = True

    if life_lost:
        player.lose_life()
        if player.is_alive():
            player.respawn()

    return collected, ghosts_eaten, life_lost
