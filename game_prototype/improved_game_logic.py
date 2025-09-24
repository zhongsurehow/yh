"""
改进的游戏逻辑处理器
集成64卦系统，修复游戏流程问题
"""

from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass
import json
import random
from datetime import datetime

from hexagram_card_manager import hexagram_manager, HexagramCard
from game_state import GameState
from data_models import Player, Card, LogEntry

@dataclass
class ActionResult:
    """行动结果"""
    success: bool
    message: str
    effects: Dict[str, Any] = None
    cost: int = 0
    
class ImprovedGameLogic:
    """改进的游戏逻辑处理器"""
    
    def __init__(self):
        self.hexagram_manager = hexagram_manager
        
    def process_player_action(self, game_state: GameState, player_id: str, action_data: dict) -> Tuple[GameState, ActionResult]:
        """处理玩家行动 - 改进版本"""
        action_type = action_data.get('action')
        player = game_state.players.get(player_id)
        
        if not player:
            return game_state, ActionResult(False, "玩家不存在")
        
        if game_state.current_player_id != player_id:
            return game_state, ActionResult(False, "不是你的回合")
        
        # 检查行动点
        if not hasattr(player, 'action_points'):
            player.action_points = 3
        
        if player.action_points <= 0 and action_type != 'end_turn':
            return game_state, ActionResult(False, "行动点不足")
        
        # 记录行动日志
        log_entry = LogEntry(
            turn=game_state.turn,
            player_id=player_id,
            action_type=action_type,
            details=action_data,
            message=f"{player.name} 执行了 {action_type}"
        )
        game_state.logs.append(log_entry.model_dump())
        
        # 处理不同类型的行动
        result = None
        if action_type == 'play_card':
            result = self._handle_play_card(game_state, player, action_data)
        elif action_type == 'meditate':
            result = self._handle_meditate(game_state, player, action_data)
        elif action_type == 'study':
            result = self._handle_study(game_state, player, action_data)
        elif action_type == 'move':
            result = self._handle_move(game_state, player, action_data)
        elif action_type == 'end_turn':
            result = self._handle_end_turn(game_state, player)
        else:
            result = ActionResult(False, f"未知行动类型: {action_type}")
        
        # 消耗行动点
        if result.success and action_type != 'end_turn':
            player.action_points -= 1
        
        # 检查胜利条件
        self._check_victory_conditions(game_state)
        
        return game_state, result
    
    def _handle_play_card(self, game_state: GameState, player: Player, action_data: dict) -> ActionResult:
        """处理打牌行动"""
        card_id = action_data.get('card_id')
        target_position = action_data.get('position', player.position)
        
        # 查找卡牌
        card_to_play = None
        for card in player.hand:
            if hasattr(card, 'id') and card.id == card_id:
                card_to_play = card
                break
            elif hasattr(card, 'card_id') and card.card_id == card_id:
                card_to_play = card
                break
        
        if not card_to_play:
            return ActionResult(False, "手牌中没有此卡牌")
        
        # 检查气值
        card_cost = getattr(card_to_play, 'cost', 0)
        if player.qi < card_cost:
            return ActionResult(False, f"气值不足，需要 {card_cost} 气")
        
        # 执行打牌
        player.hand.remove(card_to_play)
        player.qi -= card_cost
        
        # 添加到弃牌堆
        if not hasattr(game_state, 'discard_pile'):
            game_state.discard_pile = []
        game_state.discard_pile.append(card_id)
        
        # 应用卡牌效果
        effects = self._apply_card_effects(game_state, player, card_to_play, target_position)
        
        return ActionResult(
            True, 
            f"成功打出 {getattr(card_to_play, 'name', card_id)}", 
            effects, 
            card_cost
        )
    
    def _apply_card_effects(self, game_state: GameState, player: Player, card: Any, target_position: str) -> Dict[str, Any]:
        """应用卡牌效果"""
        effects = {}
        
        # 检查是否是64卦卡牌
        if hasattr(card, 'hexagram_number'):
            # 64卦卡牌效果
            hexagram_effects = getattr(card, 'effects', {})
            
            # 应用基础效果
            if 'qi_gain' in hexagram_effects:
                qi_gain = hexagram_effects['qi_gain']
                player.qi = min(100, player.qi + qi_gain)
                effects['qi_gain'] = qi_gain
            
            if 'dao_gain' in hexagram_effects:
                dao_gain = hexagram_effects['dao_gain']
                player.dao = min(100, player.dao + dao_gain)
                effects['dao_gain'] = dao_gain
            
            if 'health_gain' in hexagram_effects:
                health_gain = hexagram_effects['health_gain']
                player.health = min(100, player.health + health_gain)
                effects['health_gain'] = health_gain
            
            if 'wisdom_gain' in hexagram_effects:
                wisdom_gain = hexagram_effects['wisdom_gain']
                player.wisdom = min(100, player.wisdom + wisdom_gain)
                effects['wisdom_gain'] = wisdom_gain
            
            # 应用特殊效果
            if 'special_effect' in hexagram_effects:
                special = hexagram_effects['special_effect']
                effects['special_effect'] = self._apply_special_effect(game_state, player, special)
        
        else:
            # 传统卡牌效果
            card_effects = getattr(card, 'effects', {})
            
            # 检查effects是字典还是列表
            if isinstance(card_effects, dict):
                for effect_type, value in card_effects.items():
                    if effect_type == 'qi':
                        player.qi = min(100, player.qi + value)
                        effects['qi_change'] = value
                    elif effect_type == 'dao':
                        player.dao = min(100, player.dao + value)
                        effects['dao_change'] = value
                    elif effect_type == 'health':
                        player.health = min(100, player.health + value)
                        effects['health_change'] = value
            elif isinstance(card_effects, list):
                # 如果effects是列表，应用默认效果
                effects['card_played'] = f"打出了卡牌 {getattr(card, 'name', '未知卡牌')}"
            else:
                # 如果effects是其他类型，记录但不处理
                effects['unknown_effect'] = str(card_effects)
        
        return effects
    
    def _apply_special_effect(self, game_state: GameState, player: Player, special_effect: str) -> str:
        """应用特殊效果"""
        if special_effect == "draw_card":
            self._draw_cards(game_state, player.id, 1)
            return "抽取1张卡牌"
        elif special_effect == "extra_action":
            player.action_points += 1
            return "获得额外行动点"
        elif special_effect == "heal_all":
            for p in game_state.players.values():
                p.health = min(100, p.health + 10)
            return "所有玩家恢复10点生命"
        elif special_effect == "qi_boost":
            player.qi = min(100, player.qi + 20)
            return "获得20点气"
        elif special_effect == "bian_gua":
            if not hasattr(card, 'number') or not hasattr(card, 'changing_lines'):
                return "此卦无法变爻"

            new_hex_num = self.hexagram_manager.get_changed_hexagram(card.number, card.changing_lines)
            if new_hex_num:
                new_card = self.hexagram_manager.get_card_by_number(new_hex_num)
                if new_card:
                    player.hand.append(new_card)
                    return f"卦变，获得新卦：{new_card.name}"
            return "变卦失败"
        else:
            return f"未知特殊效果: {special_effect}"
    
    def _handle_meditate(self, game_state: GameState, player: Player, action_data: dict) -> ActionResult:
        """处理冥想行动"""
        qi_gain = 10
        dao_gain = 5
        
        player.qi = min(100, player.qi + qi_gain)
        player.dao = min(100, player.dao + dao_gain)
        
        # 调整阴阳平衡
        if hasattr(player, 'yin_energy'):
            player.yin_energy = min(100, player.yin_energy + 3)
        if hasattr(player, 'yang_energy'):
            player.yang_energy = min(100, player.yang_energy + 2)
        
        return ActionResult(
            True, 
            f"冥想成功，恢复 {qi_gain} 气，{dao_gain} 道", 
            {'qi_gain': qi_gain, 'dao_gain': dao_gain}
        )
    
    def _handle_study(self, game_state: GameState, player: Player, action_data: dict) -> ActionResult:
        """处理学习行动"""
        cost = 5
        if player.qi < cost:
            return ActionResult(False, f"气值不足，需要 {cost} 气")
        
        player.qi -= cost
        dao_gain = 8
        player.dao = min(100, player.dao + dao_gain)
        
        # 抽取卡牌
        cards_drawn = self._draw_cards(game_state, player.id, 1)
        
        return ActionResult(
            True, 
            f"学习成功，获得 {dao_gain} 道，抽取 {cards_drawn} 张卡牌", 
            {'dao_gain': dao_gain, 'cards_drawn': cards_drawn}, 
            cost
        )
    
    def _handle_move(self, game_state: GameState, player: Player, action_data: dict) -> ActionResult:
        """处理移动行动"""
        new_position = action_data.get('position')
        if not new_position:
            return ActionResult(False, "未指定移动位置")
        
        cost = 3
        if player.qi < cost:
            return ActionResult(False, f"气值不足，需要 {cost} 气")
        
        if new_position == player.position:
            return ActionResult(False, "已在该位置")
        
        player.qi -= cost
        old_position = player.position
        player.position = new_position
        
        # 位置奖励
        position_bonus = self._get_position_bonus(new_position)
        if position_bonus:
            for bonus_type, value in position_bonus.items():
                if bonus_type == 'qi':
                    player.qi = min(100, player.qi + value)
                elif bonus_type == 'dao':
                    player.dao = min(100, player.dao + value)
        
        return ActionResult(
            True, 
            f"从 {old_position} 移动到 {new_position}", 
            {'old_position': old_position, 'new_position': new_position, 'position_bonus': position_bonus}, 
            cost
        )
    
    def _handle_end_turn(self, game_state: GameState, player: Player) -> ActionResult:
        """处理结束回合"""
        # 重置行动点
        player.action_points = 3
        
        # 回合结束恢复
        player.qi = min(100, player.qi + 5)
        
        # 切换到下一个玩家
        player_ids = list(game_state.players.keys())
        current_index = player_ids.index(player.id)
        next_index = (current_index + 1) % len(player_ids)
        game_state.current_player_id = player_ids[next_index]
        
        # 如果回到第一个玩家，增加回合数
        if next_index == 0:
            game_state.turn += 1
        
        return ActionResult(True, f"{player.name} 结束回合", {'next_player': game_state.current_player_id})
    
    def _draw_cards(self, game_state: GameState, player_id: str, count: int) -> int:
        """抽取卡牌"""
        player = game_state.players.get(player_id)
        if not player:
            return 0
        
        # 确保有牌库
        if not hasattr(game_state, 'deck') or not game_state.deck:
            # 从64卦中随机生成卡牌
            available_hexagrams = self.hexagram_manager.get_all_hexagrams()
            game_state.deck = [card.id for card in random.sample(available_hexagrams, min(30, len(available_hexagrams)))]
        
        drawn = 0
        for _ in range(count):
            if game_state.deck:
                card_id = game_state.deck.pop(0)
                # 获取卡牌对象
                hexagram_card = self.hexagram_manager.get_card_by_id(card_id)
                if hexagram_card:
                    player.hand.append(hexagram_card)
                    drawn += 1
        
        return drawn
    
    def _get_position_bonus(self, position: str) -> Dict[str, int]:
        """获取位置奖励"""
        position_bonuses = {
            "乾": {"qi": 3, "dao": 2},
            "坤": {"qi": 2, "dao": 3},
            "震": {"qi": 4, "dao": 1},
            "巽": {"qi": 2, "dao": 2},
            "坎": {"qi": 1, "dao": 4},
            "离": {"qi": 3, "dao": 2},
            "艮": {"qi": 2, "dao": 3},
            "兑": {"qi": 3, "dao": 1}
        }
        return position_bonuses.get(position, {})
    
    def _check_victory_conditions(self, game_state: GameState):
        """检查胜利条件"""
        alive_players = [pid for pid, player in game_state.players.items() if player.health > 0]
        
        if len(alive_players) == 1:
            game_state.winner = alive_players[0]
            game_state.status = "finished"
        elif game_state.turn > 50:  # 回合限制
            # 按综合得分判定胜者
            best_player = max(
                game_state.players.items(),
                key=lambda x: x[1].health + x[1].qi + x[1].dao + x[1].wisdom
            )
            game_state.winner = best_player[0]
            game_state.status = "finished"
    
    def get_available_actions(self, game_state: GameState, player_id: str) -> List[str]:
        """获取可用行动列表"""
        player = game_state.players.get(player_id)
        if not player or game_state.current_player_id != player_id:
            return []
        
        actions = []
        
        # 基础行动
        actions.append("meditate")
        actions.append("end_turn")
        
        # 需要气值的行动
        if player.qi >= 3:
            actions.append("move")
        if player.qi >= 5:
            actions.append("study")
        
        # 打牌行动（如果手中有牌且有足够气值）
        if player.hand:
            for card in player.hand:
                card_cost = getattr(card, 'cost', 0)
                if player.qi >= card_cost:
                    actions.append("play_card")
                    break
        
        return actions

# 创建全局实例
improved_game_logic = ImprovedGameLogic()