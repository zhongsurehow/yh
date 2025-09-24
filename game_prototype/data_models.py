from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any

class CardEffect(BaseModel):
    type: str
    value: int
    target: str

class Card(BaseModel):
    id: str
    name: str
    
    @property
    def card_id(self) -> str:
        """获取卡牌ID，用于兼容性"""
        return self.id
    type: str
    category: Optional[str] = None
    element: str
    cost: int
    power: Optional[int] = 0
    attack: Optional[int] = 0
    defense: Optional[int] = 0
    description: str
    effects: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    link: Optional[str] = None
    # 新增字段以匹配cards.json
    rarity: Optional[str] = "common"
    trigram: Optional[str] = None
    conditions: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    flavor_text: Optional[str] = None
    artwork: Optional[str] = None
    sound_effect: Optional[str] = None

class StatusEffect(BaseModel):
    name: str
    duration: int
    value: int

class Player(BaseModel):
    id: str
    name: str
    
    @property
    def player_id(self) -> str:
        """获取玩家ID，用于兼容性"""
        return self.id
    health: int = 20
    max_health: int = 20
    defense: int = 0
    temp_attack_bonus: int = 0
    qi: int = 100
    dao: int = 50
    sincerity: int = 50
    wisdom: int = 20  # 智慧属性
    action_points: int = 3  # 行动点数
    yin: int = 50
    yang: int = 50
    # 为了兼容性，添加别名属性
    yin_energy: int = 50
    yang_energy: int = 50
    elements: Dict[str, int] = Field(default_factory=dict)
    hand: List[Card] = Field(default_factory=list)
    status_effects: List[StatusEffect] = Field(default_factory=list)
    is_bot: bool = False
    online: bool = True
    position: str = "center"

class GameState(BaseModel):
    game_id: str
    players: Dict[str, Player] = Field(default_factory=dict)
    current_player_id: Optional[str] = None
    action_points: int = 1
    turn: int = 1
    phase: str = "setup"
    board: Dict[str, Optional[str]] = Field(default_factory=dict) # position -> card_id
    season: str = "春"
    wuxing: str = "木"
    ganzhi: str = "甲子"
    jieqi: str = "立春"
    deck: List[Card] = Field(default_factory=list)
    discard_pile: List[str] = Field(default_factory=list)
    logs: List[Dict[str, Any]] = Field(default_factory=list)
    status: str = "waiting_for_players"
    winner: Optional[str] = None

class LogEntry(BaseModel):
    turn: int
    player_id: Optional[str] = None
    action_type: str
    details: Dict[str, Any]
    message: str
