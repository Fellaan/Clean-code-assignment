import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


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


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """A stand-in for dice rolls."""
    queue = list(values)
    return lambda: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_you_roll_a_1_should_end_turn():
    said = []

    score = human_turn(10, roll=dice(4, 5, 1), ask=answers("r", "r", "r", "h"), say=said.append)

    assert score == 10
    assert said == [
        "You rolled a 4.",
        "You rolled a 5.",
        "You rolled a 1 and lose your turn total.",
    ]


def test_computer_rolls_until_its_limit_and_returns_correct_value():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 6), pause=0, say=said.append)

    assert score == 34
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 34.",
    ]


def test_computer_rolls_add_up_and_holds_early_adds_them_to_computer_score():
    said = []

    score = computer_turn(91, roll=dice(4, 5), pause=0, say=said.append)

    assert score == 100
    assert said == [
        "The computer rolled a 4.",
        "The computer rolled a 5.",
        "The computer holds. Its score is 100.",
    ]


def test_computer_rolls_a_1_should_end_turn():
    said = []

    score = computer_turn(10, roll=dice(4, 5, 1), pause=0, say=said.append)

    assert score == 10
    assert said == [
        "The computer rolled a 4.",
        "The computer rolled a 5.",
        "The computer rolled a 1 and loses its turn total.",
    ]


def test_you_win_full_game():
    said = []

    winner = play(roll=dice(*[6] * 17), say=said.append, ask=answers(*["r"] * 17, "h"))

    assert winner == "you"


def test_computer_wins_full_game():
    said = []

    winner = play(roll=dice(*[6] * 17), pause=0, say=said.append, ask=answers(*["h"] * 6))

    assert winner == "computer"
