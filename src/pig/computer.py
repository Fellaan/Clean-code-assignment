"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit: int = 20):
        self.limit = limit

    def wants_to_roll(self, game):
        return not (self._reached_the_limit(game) or self._holding_wins(game))

    def _holding_wins(self, game):
        return game.scores[game.player] + game.turn_total >= game.goal

    def _reached_the_limit(self, game):
        return game.turn_total >= self.limit
   