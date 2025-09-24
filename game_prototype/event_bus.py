"""
事件总线系统 - 用于游戏中的事件管理和通信
"""

from typing import Dict, List, Callable, Any
from dataclasses import dataclass
from datetime import datetime
import uuid


@dataclass
class GameEvent:
    """游戏事件数据类"""
    id: str
    type: str
    data: Dict[str, Any]
    timestamp: datetime
    source: str = "system"
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        if not self.timestamp:
            self.timestamp = datetime.now()


class EventBus:
    """事件总线 - 管理游戏中的事件订阅和发布"""
    
    def __init__(self):
        self._subscribers: Dict[str, List[Callable]] = {}
        self._event_history: List[GameEvent] = []
        self._max_history = 1000  # 最大事件历史记录数
    
    def subscribe(self, event_type: str, callback: Callable[[GameEvent], None]):
        """订阅事件"""
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(callback)
    
    def unsubscribe(self, event_type: str, callback: Callable[[GameEvent], None]):
        """取消订阅事件"""
        if event_type in self._subscribers:
            try:
                self._subscribers[event_type].remove(callback)
            except ValueError:
                pass  # 回调不存在，忽略
    
    def publish(self, event_type: str, data: Dict[str, Any], source: str = "system") -> GameEvent:
        """发布事件"""
        event = GameEvent(
            id=str(uuid.uuid4()),
            type=event_type,
            data=data,
            timestamp=datetime.now(),
            source=source
        )
        
        # 添加到历史记录
        self._event_history.append(event)
        if len(self._event_history) > self._max_history:
            self._event_history.pop(0)
        
        # 通知订阅者
        if event_type in self._subscribers:
            for callback in self._subscribers[event_type]:
                try:
                    callback(event)
                except Exception as e:
                    print(f"Error in event callback for {event_type}: {e}")
        
        return event
    
    def get_event_history(self, event_type: str = None, limit: int = 100) -> List[GameEvent]:
        """获取事件历史"""
        events = self._event_history
        if event_type:
            events = [e for e in events if e.type == event_type]
        return events[-limit:] if limit else events
    
    def clear_history(self):
        """清空事件历史"""
        self._event_history.clear()
    
    def get_subscriber_count(self, event_type: str) -> int:
        """获取指定事件类型的订阅者数量"""
        return len(self._subscribers.get(event_type, []))
    
    def get_all_event_types(self) -> List[str]:
        """获取所有已订阅的事件类型"""
        return list(self._subscribers.keys())


# 全局事件总线实例
event_bus = EventBus()


# 常用事件类型常量
class EventTypes:
    """事件类型常量"""
    GAME_START = "game_start"
    GAME_END = "game_end"
    TURN_START = "turn_start"
    TURN_END = "turn_end"
    CARD_PLAYED = "card_played"
    CARD_DRAWN = "card_drawn"
    PLAYER_DAMAGED = "player_damaged"
    PLAYER_HEALED = "player_healed"
    WEATHER_CHANGED = "weather_changed"
    TERRAIN_CHANGED = "terrain_changed"
    COMBO_TRIGGERED = "combo_triggered"
    STRATEGIC_ACTION = "strategic_action"
    DYNAMIC_EVENT = "dynamic_event"
    AI_DECISION = "ai_decision"
    DIVINATION = "divination"
    YINYANG_BALANCE = "yinyang_balance"
    POSITION_CHANGED = "position_changed"


# 便捷函数
def publish_event(event_type: str, data: Dict[str, Any], source: str = "system") -> GameEvent:
    """发布事件的便捷函数"""
    return event_bus.publish(event_type, data, source)


def subscribe_to_event(event_type: str, callback: Callable[[GameEvent], None]):
    """订阅事件的便捷函数"""
    event_bus.subscribe(event_type, callback)


def unsubscribe_from_event(event_type: str, callback: Callable[[GameEvent], None]):
    """取消订阅事件的便捷函数"""
    event_bus.unsubscribe(event_type, callback)


# 装饰器用于自动事件发布
def auto_publish_event(event_type: str, source: str = "system"):
    """装饰器：自动发布函数执行事件"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # 执行前事件
            publish_event(f"{event_type}_start", {
                "function": func.__name__,
                "args": str(args)[:100],  # 限制长度
                "kwargs": str(kwargs)[:100]
            }, source)
            
            try:
                result = func(*args, **kwargs)
                # 执行成功事件
                publish_event(f"{event_type}_success", {
                    "function": func.__name__,
                    "result": str(result)[:100] if result else None
                }, source)
                return result
            except Exception as e:
                # 执行失败事件
                publish_event(f"{event_type}_error", {
                    "function": func.__name__,
                    "error": str(e)
                }, source)
                raise
        
        return wrapper
    return decorator


if __name__ == "__main__":
    # 测试代码
    def test_callback(event: GameEvent):
        print(f"收到事件: {event.type} - {event.data}")
    
    # 订阅事件
    subscribe_to_event(EventTypes.CARD_PLAYED, test_callback)
    
    # 发布事件
    publish_event(EventTypes.CARD_PLAYED, {
        "player_id": "player1",
        "card_id": "qian",
        "target": "player2"
    })
    
    # 查看历史
    history = event_bus.get_event_history()
    print(f"事件历史: {len(history)} 个事件")