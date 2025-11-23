from __future__ import annotations

from argparse import ArgumentParser
from rl_maze_game.game import move_agent


def main() -> None:
    parser = ArgumentParser(prog="rl-maze-game")
    parser.add_argument("--pos", help="start position as x,y", default="0,0")
    parser.add_argument(
        "--action",
        help="action to apply",
        choices=["up", "down", "left", "right"],
        default="up",
    )
    args = parser.parse_args()
    x, y = [int(p) for p in args.pos.split(",")]
    new = move_agent((x, y), args.action)
    print(new)


if __name__ == "__main__":
    main()
