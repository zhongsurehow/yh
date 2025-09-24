from .base import Action

class StudyAction(Action):
    """Action to spend Qi to draw a card."""

    def validate(self) -> bool:
        return self.player.qi >= 2 and len(self.game.state.deck) > 0

    def execute(self) -> "GameState":
        self.player.qi -= 2
        new_card = self.game.state.deck.pop()
        self.player.hand.append(new_card)

        message = f"{self.player.name} studied and drew {new_card.name}."
        self.game._add_log("STUDY", self.player_id, {"card_drawn": new_card.id}, message)

        return self.game.state
