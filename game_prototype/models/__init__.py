"""
天机变游戏数据模型模块

包含所有游戏数据模型的定义，包括：
- 玩家模型
- 游戏状态模型
- 行动模型
- 易学相关模型
"""

from .player_model import Player, PlayerState, PlayerStats
from .game_state_model import GameHistory
from .action_model import BaseGameAction as GameAction, ActionCost, ActionEffect

# 直接从models.py导入Pydantic GameState模型
import sys
import os
parent_dir = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, parent_dir)

# 直接导入data_models.py中的GameState
import importlib.util
spec = importlib.util.spec_from_file_location("data_models_file", os.path.join(parent_dir, "data_models.py"))
models_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(models_module)
GameState = models_module.GameState

__all__ = [
    # 玩家模型
    'Player',
    'PlayerState', 
    'PlayerStats',
    
    # 游戏状态模型
    'GameState',
    'GameHistory',
    
    # 行动模型
    'GameAction',
    'ActionCost',
    'ActionEffect'
]

__version__ = "1.0.0"