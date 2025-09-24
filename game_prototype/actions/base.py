from abc import ABC, abstractmethod
from game_prototype.data_models import GameState
from game_prototype.game_logic import Game

class Action(ABC):
    """Abstract base class for all game actions."""

    def __init__(self, game: Game, player_id: str, action_data: dict):
        self.game = game
        self.game_state = game.state
        self.player_id = player_id
        self.action_data = action_data
        self.player = self.game_state.players[player_id]

    @abstractmethod
    def validate(self) -> bool:
        """Validate if the action is legal."""
        pass

    @abstractmethod
    def execute(self) -> GameState:
        """Execute the action and return the new game state."""
        pass
