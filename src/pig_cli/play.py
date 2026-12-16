"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_wants_to_roll(score, turn_total):
    """True if turn total is less than COMPUTER_HOLDS_AT and if computer total is less than GOAL"""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def roll_die() -> int:
    return random.randint(1, 6)


def human_turn(human_score: int, roll=roll_die, say=print, ask=input):
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            human_score += turn_total
            say(f"You hold. Your score is {human_score}.")
            return human_score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return human_score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(computer_score: int, roll=roll_die, pause=0.5, say=print):
    turn_total = 0
    while computer_wants_to_roll(computer_score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return computer_score
        turn_total += value
        say(f"The computer rolled a {value}.")
    computer_score += turn_total
    say(f"The computer holds. Its score is {computer_score}.")
    return computer_score


def play(roll=roll_die, pause=0.5, say=print, ask=input):
    human_score = 0
    computer_score = 0
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        human_score = human_turn(human_score, roll, say, ask)
        if human_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, roll, pause, say)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {human_score}, the computer {computer_score}.")


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
