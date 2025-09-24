from typing import List, Dict, Optional, Any

from core.interfaces import IPlayer, IGameState, IGameAction
from core.base_types import PlayerId, ActionType, GamePhase, ResourceType
from models import Player as PlayerData, GameState as GameStateData

class Player(PlayerData):
    """
    Represents a player in the game, extending Pydantic data model.
    """
    @property
    def player_id(self) -> PlayerId:
        return self.id

    # name property is inherited from PlayerData model

    # Add other player properties and methods
    @property
    def player_type(self):
        return "human" # Placeholder

    @property
    def is_active(self) -> bool:
        return self.online

    def get_info(self):
        # Placeholder implementation
        return None

    def choose_action(self, game_state: 'IGameState', available_actions: List['IGameAction']) -> Optional['IGameAction']:
        # Placeholder for AI or player input logic
        return None

    def on_action_result(self, action: 'IGameAction', result) -> None:
        # Placeholder
        pass

    def on_game_event(self, event) -> None:
        # Placeholder
        pass

    def update_state(self, game_state: 'IGameState') -> None:
        # Placeholder
        pass


class GameState(GameStateData):
    """
    Represents the entire game state, extending Pydantic data model.
    """
    @property
    def current_phase(self) -> GamePhase:
        return self.phase

    @property
    def round_number(self) -> int:
        return self.turn

    @property
    def current_player(self) -> Optional[PlayerId]:
        return self.current_player_id

    def get_player_ids(self) -> List[PlayerId]:
        """获取所有玩家ID列表"""
        return list(self.players.keys())

    def initialize_game(self, players: List[IPlayer]) -> None:
        self.players = {p.player_id: Player.model_validate(p) for p in players}
        if self.players:
            self.current_player_id = list(self.players.keys())[0]
        self.status = "initialized"

    def get_player_info(self, player_id: PlayerId) -> Optional[Player]:
        return self.players.get(player_id)

    def update_player_resources(self, player_id: PlayerId, resource_changes: Dict[ResourceType, int]) -> bool:
        # Placeholder implementation
        player = self.players.get(player_id)
        if not player:
            return False
        # Update logic would go here
        return True

    def get_available_actions(self, player_id: PlayerId) -> List[ActionType]:
        """获取玩家可用的动作类型"""
        if player_id not in self.players:
            return []
        
        player = self.players[player_id]
        available_actions = []
        
        # 基本动作
        available_actions.extend(['meditate', 'study', 'move'])
        
        # 如果有手牌，可以出牌
        if hasattr(player, 'hand') and player.hand:
            available_actions.append('play_card')
        
        # 如果有足够的道行，可以使用策略
        if hasattr(player, 'dao') and player.dao >= 2:
            available_actions.append('strategic_action')
        
        # 总是可以结束回合
        available_actions.append('end_turn')
        
        return available_actions

    def is_game_over(self) -> bool:
        # Placeholder
        return False

    def get_winner(self) -> Optional[PlayerId]:
        # Placeholder
        return None

    def get_scores(self) -> Dict[PlayerId, int]:
        # Placeholder
        return {p_id: p.dao for p_id, p in self.players.items()}

    def save_state(self) -> Dict[str, Any]:
        return self.model_dump()

    def load_state(self, state_data: Dict[str, Any]) -> bool:
        try:
            new_state = GameState.model_validate(state_data)
            for key, value in new_state.model_dump().items():
                setattr(self, key, value)
            return True
        except Exception:
            return False
