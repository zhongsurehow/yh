from .base import Action

class MoveAction(Action):
    """Action to move to a new palace."""

    def validate(self) -> bool:
        return self.player.qi >= 1

    def execute(self) -> "GameState":
        position = self.action_data.get('position')
        self.player.qi -= 1
        self.player.position = position

        message = f"{self.player.name} moved to palace {position}."
        self.game._add_log("MOVE", self.player_id, {"position": position}, message)

        return self.game.state
