"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "r"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 15. Roll or hold? [r/h] "
    )


def test_you_roll_1_and_computer_rolls_1(run):
    output = run(["r"], [1, 1, 6])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize(
    "inputs",
    [
        "x",
        " ",
        "y",
    ],
)
def test_any_answer_but_h_rolls(run, inputs):
    output = run(inputs, [4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize("inputs", ["h", "H"])
def test_h_in_upper_and_lower_case_works(run, inputs):
    output = run(inputs, [1])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\nYour turn total is 0. Roll or hold? [r/h] "
    )


def test_you_win_and_press_n(run):
    rolls = [6] * 17
    inputs = ["r"] * 17 + ["h"] + ["n"]

    output = run(inputs, rolls)

    assert output.endswith("You win!\nPlay again? [y/n] Bye!\n")


def test_computer_wins_by_holding_below_limit(run):
    rolls = [6, 6, 6, 6] * 6 + [6]
    inputs = ["h"] * 5 + ["y"]

    output = run(inputs, rolls)

    assert output.endswith(
        "The computer holds. Its score is 102.\n"
        "The computer wins.\n"
        "Play again? [y/n] Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )
