"""Computer players for Pig.

Creates a strategy for the computer to follow.
This decides when the computer should roll and when it should hold.
If the computer total is higher than the goal, it should hold and win.
"""


class HoldAt:
    def __init__(self, limit: int = 20):
        self.limit = limit

    def wants_to_roll(self, game):
        """Returns true if both of the statements are false.
        Decides if it wants to continue rolling or not."""
        return not (self._reached_the_limit(game) or self._holding_wins(game))

    def _holding_wins(self, game):
        """Returns true if the score of the current player is greater than the goal"""
        return game.scores[game.player] + game.turn_total >= game.goal

    def _reached_the_limit(self, game):
        """Returns true if the turn total of rolls is greater than the limit"""
        return game.turn_total >= self.limit


def play_turn(game, strategy):
    rolls = []
    while strategy.wants_to_roll(game):
        die_value = game.roll()
        rolls.append(die_value)
        if die_value == 1:
            return rolls

    game.hold()
    return rolls
