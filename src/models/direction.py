from enum import Enum


class Direction(Enum):
    """Represent movement directions and maze wall values."""

    NORTH = 0b0001
    EAST = 0b0010
    SOUTH = 0b0100
    WEST = 0b1000