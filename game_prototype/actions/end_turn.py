from .base import Action

class EndTurnAction(Action):
    """Action to end a player's turn."""

    def validate(self) -> bool:
        return True

    def execute(self) -> "GameState":
        # This action doesn't consume an action point, it *is* the end of actions.
        # The logic for ending the turn will be handled in the main game loop
        # after all actions are processed. This class is mostly a placeholder
        # for the command pattern.
        return self.game_state
