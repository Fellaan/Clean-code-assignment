import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_the_computer_holds_at_20():
    assert not computer_wants_to_roll(20, 22)


@pytest.mark.parametrize(("total_score", "turn_total"), [(0, 19), (20, 18)])
def test_the_computer_rolls_when_turn_total_less_than_20(total_score, turn_total):
    assert computer_wants_to_roll(total_score, turn_total)


@pytest.mark.parametrize("answer", ["h", "H"])
def test_is_hold_is_true_when_answer_is_any_case_h(answer):
    assert is_hold(answer)


@pytest.mark.parametrize("answer", [" h", "h ", " h "])
def test_is_hold_is_true_with_whitespace(answer):
    assert is_hold(answer)


@pytest.mark.parametrize("answer", ["x", "y", "r", " "])
def test_is_hold_is_false_when_answer_is_not_h(answer):
    assert not is_hold(answer)
