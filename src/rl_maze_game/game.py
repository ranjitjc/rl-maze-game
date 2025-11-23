from typing import Tuple


def move_agent(position: Tuple[int, int], action: str) -> Tuple[int, int]:
    """Move agent in a simple 2D grid.

    action: 'up', 'down', 'left', 'right'
    """
    x, y = position
    if action == "up":
        return x, y - 1
    if action == "down":
        return x, y + 1
    if action == "left":
        return x - 1, y
    if action == "right":
        return x + 1, y
    return position
