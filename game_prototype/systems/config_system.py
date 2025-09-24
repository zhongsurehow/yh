"""
天机变游戏配置管理系统
提供类型安全的配置管理、验证和持久化功能
"""

import json
import os
import logging
from typing import Dict, Any, Optional, Type, TypeVar, Generic, Union, List
from dataclasses import dataclass, field, asdict
from pathlib import Path
from abc import ABC, abstractmethod
import threading

from core.interfaces import IConfigManager
from core.base_types import GamePhase, PlayerType, WuxingElement, BaguaType
from core.exceptions import ConfigurationException
from core.constants import *

logger = logging.getLogger(__name__)

T = TypeVar('T')

class ConfigValidator(ABC):
    """配置验证器基类"""
    
    @abstractmethod
    def validate(self, value: Any) -> bool:
        """验证配置值"""
        pass
    
    @abstractmethod
    def get_error_message(self, value: Any) -> str:
        """获取错误信息"""
        pass

class RangeValidator(ConfigValidator):
    """范围验证器"""
    
    def __init__(self, min_value: Union[int, float], max_value: Union[int, float]):
        self.min_value = min_value
        self.max_value = max_value
    
    def validate(self, value: Any) -> bool:
        try:
            return self.min_value <= value <= self.max_value
        except (TypeError, ValueError):
            return False
    
    def get_error_message(self, value: Any) -> str:
        return f"值 {value} 不在范围 [{self.min_value}, {self.max_value}] 内"

class ChoiceValidator(ConfigValidator):
    """选择验证器"""
    
    def __init__(self, choices: List[Any]):
        self.choices = choices
    
    def validate(self, value: Any) -> bool:
        return value in self.choices
    
    def get_error_message(self, value: Any) -> str:
        return f"值 {value} 不在允许的选择 {self.choices} 中"

class TypeValidator(ConfigValidator):
    """类型验证器"""
    
    def __init__(self, expected_type: Type):
        self.expected_type = expected_type
    
    def validate(self, value: Any) -> bool:
        return isinstance(value, self.expected_type)
    
    def get_error_message(self, value: Any) -> str:
        return f"值 {value} 的类型 {type(value)} 不匹配期望类型 {self.expected_type}"

@dataclass
class ConfigField:
    """配置字段定义"""
    name: str
    default_value: Any
    description: str = ""
    validator: Optional[ConfigValidator] = None
    required: bool = True
    category: str = "general"

@dataclass
class GameConfig:
    """游戏配置数据类"""
    
    # ==================== 基础游戏配置 ====================
    max_players: int = 4
    min_players: int = 2
    default_player_type: PlayerType = PlayerType.HUMAN
    
    # ==================== 资源配置 ====================
    initial_qi: int = 100
    initial_wisdom: int = 50
    initial_influence: int = 30
    initial_culture: int = 20
    max_resource_value: int = 1000
    
    # ==================== 回合配置 ====================
    max_rounds: int = 50
    round_time_limit: int = 300  # 秒
    
    # ==================== 八卦系统配置 ====================
    enable_bagua_system: bool = True
    bagua_affinity_bonus: float = 0.2
    bagua_conflict_penalty: float = 0.1
    
    # ==================== 五行系统配置 ====================
    enable_wuxing_system: bool = True
    wuxing_generation_bonus: float = 0.15
    wuxing_destruction_penalty: float = 0.1
    
    # ==================== 阴阳系统配置 ====================
    enable_yinyang_system: bool = True
    yinyang_balance_bonus: float = 0.1
    yinyang_imbalance_penalty: float = 0.05
    
    # ==================== 修炼系统配置 ====================
    enable_cultivation_system: bool = True
    cultivation_levels: List[str] = field(default_factory=lambda: [
        "凡人", "练气", "筑基", "金丹", "元婴", "化神", "炼虚", "合体", "大乘", "渡劫"
    ])
    
    # ==================== AI配置 ====================
    ai_difficulty: str = "normal"  # easy, normal, hard, expert
    ai_thinking_time: float = 1.0  # 秒
    ai_random_factor: float = 0.1  # 随机性因子
    
    ai_strategy_weights: Dict[str, float] = field(default_factory=lambda: {
        "resource_priority": 0.3,
        "culture_priority": 0.25,
        "influence_priority": 0.25,
        "balance_priority": 0.2
    })
    
    # ==================== UI配置 ====================
    enable_animations: bool = True
    animation_speed: float = 1.0
    show_tooltips: bool = True
    auto_save_interval: int = 300  # 秒
    
    # ==================== 调试配置 ====================
    show_debug_info: bool = False
    show_ai_thinking: bool = True
    highlight_valid_moves: bool = True
    
    # ==================== 平衡性配置 ====================
    action_costs: Dict[str, int] = field(default_factory=lambda: {
        "basic_action": 1,
        "special_action": 2,
        "ultimate_action": 3
    })
    
    reward_multipliers: Dict[str, float] = field(default_factory=lambda: {
        "culture_bonus": 1.0,
        "wisdom_bonus": 1.0,
        "influence_bonus": 1.0
    })
    
    # ==================== 日志配置 ====================
    log_level: str = "INFO"
    enable_game_log: bool = True
    enable_performance_log: bool = False
    
    # ==================== 存档配置 ====================
    auto_save: bool = True
    save_format: str = "json"  # json, binary
    backup_count: int = 5
    
    # ==================== 网络配置 ====================
    enable_multiplayer: bool = False
    server_port: int = 8888
    max_connections: int = 4

class ConfigManager(IConfigManager):
    """配置管理器实现"""
    
    def __init__(self, config_file: str = "game_config.json"):
        self.config_file = config_file
        self.config = GameConfig()
        self.config_fields: Dict[str, ConfigField] = {}
        self._lock = threading.RLock()
        
        # 注册配置字段
        self._register_config_fields()
        
        # 尝试加载现有配置
        if os.path.exists(config_file):
            try:
                self.load_config()
            except Exception as e:
                logger.warning(f"加载配置文件失败: {e}，使用默认配置")
        
        logger.info(f"配置管理器初始化完成，配置文件: {self.config_file}")
    
    def _register_config_fields(self) -> None:
        """注册配置字段及其验证器"""
        # 这里可以添加更多的配置字段验证
        pass
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        with self._lock:
            if hasattr(self.config, key):
                return getattr(self.config, key)
            else:
                logger.warning(f"配置键 '{key}' 不存在，返回默认值 {default}")
                return default
    
    def set(self, key: str, value: Any) -> None:
        """设置配置值"""
        with self._lock:
            # 验证配置
            if key in self.config_fields:
                field = self.config_fields[key]
                if field.validator and not field.validator.validate(value):
                    error_msg = field.validator.get_error_message(value)
                    raise ConfigurationException(f"配置验证失败 '{key}': {error_msg}")
            
            # 设置值
            if hasattr(self.config, key):
                setattr(self.config, key, value)
                logger.debug(f"配置已更新: {key} = {value}")
            else:
                raise ConfigurationException(f"未知的配置键: {key}")
    
    def update(self, config_dict: Dict[str, Any]) -> None:
        """批量更新配置"""
        with self._lock:
            for key, value in config_dict.items():
                try:
                    self.set(key, value)
                except ConfigurationException as e:
                    logger.error(f"更新配置失败: {e}")
                    raise
    
    def load_config(self, file_path: Optional[str] = None) -> None:
        """从文件加载配置"""
        config_file = file_path or self.config_file
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config_data = json.load(f)
            
            # 验证并应用配置
            for key, value in config_data.items():
                if hasattr(self.config, key):
                    try:
                        self.set(key, value)
                    except ConfigurationException as e:
                        logger.warning(f"跳过无效配置项 {key}: {e}")
                else:
                    logger.warning(f"跳过未知配置项: {key}")
            
            logger.info(f"配置加载成功: {config_file}")
            
        except FileNotFoundError:
            logger.warning(f"配置文件不存在: {config_file}")
        except json.JSONDecodeError as e:
            logger.error(f"配置文件格式错误: {e}")
            raise ConfigurationException(f"无法解析配置文件 {config_file}: {e}")
        except Exception as e:
            logger.error(f"加载配置文件时发生错误: {e}")
            raise ConfigurationException(f"无法加载配置文件 {config_file}: {e}")
    
    def save_config(self, file_path: Optional[str] = None) -> None:
        """保存配置到文件"""
        config_file = file_path or self.config_file
        
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(config_file), exist_ok=True)
            
            # 转换为字典
            config_dict = asdict(self.config)
            
            # 保存到文件
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(config_dict, f, ensure_ascii=False, indent=2)
            
            logger.info(f"配置保存成功: {config_file}")
            
        except Exception as e:
            logger.error(f"保存配置文件时发生错误: {e}")
            raise ConfigurationException(f"无法保存配置文件 {config_file}: {e}")
    
    def reset_to_defaults(self) -> None:
        """重置为默认配置"""
        with self._lock:
            self.config = GameConfig()
            logger.info("配置已重置为默认值")

# ==================== 全局配置管理器 ====================
_global_config_manager: Optional[ConfigManager] = None

def get_config_manager() -> ConfigManager:
    """获取全局配置管理器实例"""
    global _global_config_manager
    if _global_config_manager is None:
        _global_config_manager = ConfigManager()
    return _global_config_manager

def get_config(key: str, default: Any = None) -> Any:
    """获取配置值的便捷函数"""
    return get_config_manager().get(key, default)

def set_config(key: str, value: Any) -> None:
    """设置配置值的便捷函数"""
    get_config_manager().set(key, value)

__all__ = [
    'ConfigValidator',
    'RangeValidator', 
    'ChoiceValidator',
    'TypeValidator',
    'ConfigField',
    'GameConfig',
    'ConfigManager',
    'get_config_manager',
    'get_config',
    'set_config',
]