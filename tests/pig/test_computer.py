"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [x] 1. HoldAt(20) rolls when the turn total is 0
# [x] 2. HoldAt(20) holds when the turn total is 20
# [x] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
# [x] 4. the limit is 20 by default
# [x] 5. the limit can be chosen: HoldAt(10) holds at 10
# [x] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
# [x] 7. rolls when holding is one short of winning: score 95, turn total 4

# play_turn
# [x] 8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
# [x] 9. stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
# [x] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
# [x] 11. can win the game: score 95, a 6, and Ada has won
# [x] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


@pytest.mark.parametrize(
    "limit, turn_total, should_roll",
    [
        (20, 0, True),
        (20, 20, False),
        (20, 19, True),
        (20, 25, False),
        (10, 10, False),
        (10, 9, True),
    ],
)
def test_hold_at_different_limits_and_turn_totals(game, limit, turn_total, should_roll):
    game.turn_total = turn_total
    strategy = HoldAt(limit)

    assert strategy.wants_to_roll(game) == should_roll


def test_limit_is_20_by_default(game):
    game.turn_total = 20
    strategy = HoldAt()

    assert not strategy.wants_to_roll(game)


def test_hold_at_lower_total_if_it_wins_game(game):
    game.scores[game.player] = game.goal - 5
    game.turn_total = 10
    strategy = HoldAt()

    assert not strategy.wants_to_roll(game)


def test_rolls_when_holding_is_one_short_of_winning(game):
    game.scores[game.player] = game.goal - 5
    game.turn_total = 4
    strategy = HoldAt()

    assert strategy.wants_to_roll(game)


def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_play_turn_rolls_1_gives_score_of_0_and_ends_turn(game, fake_die):
    game.die = fake_die(5, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_play_turn_rolls_return_correct_rolls(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    rolls = play_turn(game, HoldAt(20))

    assert rolls == [6, 6, 6, 4]


def test_play_turn_can_win_game(game, fake_die):
    game.die = fake_die(6)
    game.scores["Ada"] = 95

    play_turn(game, HoldAt(20))

    assert game.winner == "Ada"


def test_play_turn_two_computers_can_play_a_full_game(game, fake_die):
    game.die = fake_die(*[6, 6, 6, 6, 1] * 4, 6)
    players = {"Ada": HoldAt(20), "Bo": HoldAt(20)}

    while game.winner is None:
        play_turn(game, players[game.player])

    assert game.winner == "Ada"
    assert game.scores["Ada"] == 102
    assert game.scores["Bo"] == 0


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
