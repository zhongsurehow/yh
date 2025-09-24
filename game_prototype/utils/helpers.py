"""
辅助工具函数模块

提供游戏开发中常用的工具函数，包括数据验证、转换、数学计算、
字符串处理、文件操作和调试工具等。

作者: 游戏开发团队
版本: 1.0.0
"""

import os
import json
import math
import time
import uuid
import shutil
import functools
from typing import Any, Dict, List, Tuple, Optional, Union
from datetime import datetime
from pathlib import Path

from core.base_types import Position, ActionType, GamePhase, PlayerType


# ==================== 数据验证 ====================

def validate_position(position: Position) -> bool:
    """验证位置坐标是否有效"""
    try:
        return (
            isinstance(position.x, int) and 
            isinstance(position.y, int) and
            0 <= position.x <= 100 and 
            0 <= position.y <= 100
        )
    except (AttributeError, TypeError):
        return False


def validate_player_id(player_id: str) -> bool:
    """验证玩家ID是否有效"""
    return (
        isinstance(player_id, str) and 
        len(player_id) > 0 and 
        len(player_id) <= 50 and
        player_id.isalnum()
    )


def validate_action_type(action_type: ActionType) -> bool:
    """验证行动类型是否有效"""
    return isinstance(action_type, ActionType)


def validate_config_value(key: str, value: Any, expected_type: type) -> bool:
    """验证配置值是否有效"""
    try:
        if not isinstance(key, str) or len(key) == 0:
            return False
        return isinstance(value, expected_type)
    except (TypeError, ValueError):
        return False


def validate_game_state(game_state: Dict[str, Any]) -> bool:
    """验证游戏状态是否有效"""
    required_keys = ['phase', 'current_player', 'round', 'players']
    try:
        return all(key in game_state for key in required_keys)
    except (TypeError, AttributeError):
        return False


# ==================== 数据转换 ====================

def position_to_string(position: Position) -> str:
    """将位置转换为字符串"""
    return f"{position.x},{position.y}"


def string_to_position(position_str: str) -> Optional[Position]:
    """将字符串转换为位置"""
    try:
        x, y = map(int, position_str.split(','))
        return Position(x=x, y=y)
    except (ValueError, AttributeError):
        return None


def serialize_game_data(data: Any) -> str:
    """序列化游戏数据为JSON字符串"""
    try:
        return json.dumps(data, default=str, ensure_ascii=False, indent=2)
    except (TypeError, ValueError) as e:
        raise ValueError(f"序列化失败: {e}")


def deserialize_game_data(data_str: str) -> Any:
    """反序列化JSON字符串为游戏数据"""
    try:
        return json.loads(data_str)
    except (json.JSONDecodeError, TypeError) as e:
        raise ValueError(f"反序列化失败: {e}")


def convert_coordinates(x: float, y: float, from_system: str, to_system: str) -> Tuple[float, float]:
    """坐标系转换"""
    # 简化实现，实际可能需要更复杂的转换逻辑
    if from_system == to_system:
        return x, y
    elif from_system == "screen" and to_system == "world":
        return x / 100.0, y / 100.0
    elif from_system == "world" and to_system == "screen":
        return x * 100.0, y * 100.0
    else:
        return x, y


# ==================== 数学计算 ====================

def calculate_distance(pos1: Position, pos2: Position) -> float:
    """计算两点间距离"""
    dx = pos2.x - pos1.x
    dy = pos2.y - pos1.y
    return math.sqrt(dx * dx + dy * dy)


def calculate_direction(from_pos: Position, to_pos: Position) -> float:
    """计算方向角度（弧度）"""
    dx = to_pos.x - from_pos.x
    dy = to_pos.y - from_pos.y
    return math.atan2(dy, dx)


def normalize_angle(angle: float) -> float:
    """标准化角度到[0, 2π)范围"""
    while angle < 0:
        angle += 2 * math.pi
    while angle >= 2 * math.pi:
        angle -= 2 * math.pi
    return angle


def interpolate_value(start: float, end: float, t: float) -> float:
    """线性插值"""
    return start + (end - start) * clamp_value(t, 0.0, 1.0)


def clamp_value(value: float, min_val: float, max_val: float) -> float:
    """限制值在指定范围内"""
    return max(min_val, min(value, max_val))


# ==================== 字符串处理 ====================

def format_time(timestamp: Optional[datetime] = None) -> str:
    """格式化时间"""
    if timestamp is None:
        timestamp = datetime.now()
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")


def format_number(number: Union[int, float], precision: int = 2) -> str:
    """格式化数字"""
    if isinstance(number, int):
        return f"{number:,}"
    else:
        return f"{number:,.{precision}f}"


def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """截断字符串"""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def sanitize_input(text: str) -> str:
    """清理输入字符串"""
    # 移除危险字符，保留基本字符
    allowed_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-.")
    return ''.join(c for c in text if c in allowed_chars)


def generate_id(prefix: str = "") -> str:
    """生成唯一ID"""
    unique_id = str(uuid.uuid4()).replace('-', '')[:8]
    return f"{prefix}{unique_id}" if prefix else unique_id


# ==================== 文件操作 ====================

def ensure_directory(path: Union[str, Path]) -> None:
    """确保目录存在"""
    Path(path).mkdir(parents=True, exist_ok=True)


def safe_file_write(file_path: Union[str, Path], content: str, encoding: str = 'utf-8') -> bool:
    """安全写入文件"""
    try:
        path = Path(file_path)
        ensure_directory(path.parent)
        
        # 先写入临时文件，然后重命名
        temp_path = path.with_suffix(path.suffix + '.tmp')
        with open(temp_path, 'w', encoding=encoding) as f:
            f.write(content)
        
        # 原子性重命名
        temp_path.replace(path)
        return True
    except (IOError, OSError) as e:
        print(f"文件写入失败: {e}")
        return False


def safe_file_read(file_path: Union[str, Path], encoding: str = 'utf-8') -> Optional[str]:
    """安全读取文件"""
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            return f.read()
    except (IOError, OSError, UnicodeDecodeError) as e:
        print(f"文件读取失败: {e}")
        return None


def backup_file(file_path: Union[str, Path], backup_suffix: str = '.bak') -> bool:
    """备份文件"""
    try:
        source = Path(file_path)
        if not source.exists():
            return False
        
        backup = source.with_suffix(source.suffix + backup_suffix)
        shutil.copy2(source, backup)
        return True
    except (IOError, OSError) as e:
        print(f"文件备份失败: {e}")
        return False


def cleanup_temp_files(directory: Union[str, Path], pattern: str = "*.tmp") -> int:
    """清理临时文件"""
    try:
        path = Path(directory)
        temp_files = list(path.glob(pattern))
        count = 0
        for temp_file in temp_files:
            try:
                temp_file.unlink()
                count += 1
            except OSError:
                continue
        return count
    except (OSError, ValueError):
        return 0


# ==================== 调试工具 ====================

def debug_print(*args, **kwargs) -> None:
    """调试打印"""
    timestamp = format_time()
    print(f"[DEBUG {timestamp}]", *args, **kwargs)


def log_function_call(func):
    """函数调用日志装饰器"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        debug_print(f"调用函数: {func.__name__}")
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            end_time = time.time()
            debug_print(f"函数 {func.__name__} 执行完成，耗时: {end_time - start_time:.4f}秒")
            return result
        except Exception as e:
            end_time = time.time()
            debug_print(f"函数 {func.__name__} 执行失败，耗时: {end_time - start_time:.4f}秒，错误: {e}")
            raise
    return wrapper


def measure_time(func):
    """测量函数执行时间装饰器"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} 执行时间: {end_time - start_time:.4f}秒")
        return result
    return wrapper


def create_debug_info(obj: Any) -> Dict[str, Any]:
    """创建对象调试信息"""
    return {
        'type': type(obj).__name__,
        'id': id(obj),
        'str': str(obj),
        'repr': repr(obj),
        'attributes': [attr for attr in dir(obj) if not attr.startswith('_')],
        'timestamp': format_time()
    }


def format_debug_output(data: Dict[str, Any]) -> str:
    """格式化调试输出"""
    lines = []
    lines.append("=" * 50)
    lines.append(f"调试信息 - {data.get('timestamp', 'Unknown')}")
    lines.append("=" * 50)
    
    for key, value in data.items():
        if key != 'timestamp':
            lines.append(f"{key}: {value}")
    
    lines.append("=" * 50)
    return '\n'.join(lines)