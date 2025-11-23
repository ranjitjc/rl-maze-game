from rl_maze_game.game import move_agent


def test_move_up():
    assert move_agent((1, 1), "up") == (1, 0)


def test_invalid_action():
    assert move_agent((0, 0), "noop") == (0, 0)
