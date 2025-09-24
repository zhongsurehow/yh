"""
增强的游戏机制系统
包含连击系统、位置策略、天气效果、动态事件等高级玩法
"""

from typing import Dict, List, Tuple, Any, Optional
from enum import Enum
import random
import time
from dataclasses import dataclass
from data_models import Player, GameState, Card, StatusEffect

class StrategicDepth(Enum):
    """策略深度等级"""
    BASIC = "基础"
    INTERMEDIATE = "进阶" 
    ADVANCED = "高级"
    MASTER = "大师"

class WeatherType(Enum):
    """天气类型"""
    CLEAR = "晴朗"
    RAIN = "雨天"
    STORM = "暴风雨"
    FOG = "雾天"
    SNOW = "雪天"

@dataclass
class WeatherEffect:
    """天气效果"""
    name: str
    description: str
    qi_modifier: float
    damage_modifier: float
    movement_modifier: float
    special_effects: Dict[str, Any]

@dataclass
class PositionalAdvantage:
    """位置优势"""
    name: str
    attack_bonus: float
    defense_bonus: float
    qi_bonus: int
    movement_cost: int
    special_abilities: List[str]

class EnhancedMechanics:
    """增强游戏机制类"""
    
    def __init__(self):
        self.initialize_systems()
    
    def initialize_systems(self):
        """初始化各种系统"""
        self.setup_positional_system()
        self.setup_weather_system()
        self.setup_combo_system()
        self.setup_terrain_effects()
        
    def setup_positional_system(self):
        """设置位置系统"""
        self.positional_system = {
            "center": PositionalAdvantage(
                name="太极中心",
                attack_bonus=0.0,
                defense_bonus=0.2,
                qi_bonus=2,
                movement_cost=0,
                special_abilities=["平衡", "调和"]
            ),
            "north": PositionalAdvantage(
                name="坎位·北方",
                attack_bonus=0.1,
                defense_bonus=0.0,
                qi_bonus=1,
                movement_cost=2,
                special_abilities=["水系增强", "流动"]
            ),
            "northeast": PositionalAdvantage(
                name="艮位·东北",
                attack_bonus=0.0,
                defense_bonus=0.15,
                qi_bonus=0,
                movement_cost=3,
                special_abilities=["山系增强", "稳固"]
            ),
            "east": PositionalAdvantage(
                name="震位·东方",
                attack_bonus=0.2,
                defense_bonus=0.0,
                qi_bonus=0,
                movement_cost=2,
                special_abilities=["雷系增强", "震慑"]
            ),
            "southeast": PositionalAdvantage(
                name="巽位·东南",
                attack_bonus=0.05,
                defense_bonus=0.05,
                qi_bonus=1,
                movement_cost=1,
                special_abilities=["风系增强", "灵活"]
            ),
            "south": PositionalAdvantage(
                name="离位·南方",
                attack_bonus=0.25,
                defense_bonus=-0.1,
                qi_bonus=0,
                movement_cost=2,
                special_abilities=["火系增强", "爆发"]
            ),
            "southwest": PositionalAdvantage(
                name="坤位·西南",
                attack_bonus=-0.1,
                defense_bonus=0.25,
                qi_bonus=1,
                movement_cost=2,
                special_abilities=["地系增强", "承载"]
            ),
            "west": PositionalAdvantage(
                name="兑位·西方",
                attack_bonus=0.1,
                defense_bonus=0.1,
                qi_bonus=1,
                movement_cost=2,
                special_abilities=["金系增强", "锋利"]
            ),
            "northwest": PositionalAdvantage(
                name="乾位·西北",
                attack_bonus=0.15,
                defense_bonus=0.1,
                qi_bonus=2,
                movement_cost=3,
                special_abilities=["天系增强", "领导"]
            )
        }
    
    def setup_weather_system(self):
        """设置天气系统"""
        self.weather_effects = [
            WeatherEffect(
                name="晴朗",
                description="万里无云，阳气充沛",
                qi_modifier=1.2,
                damage_modifier=1.0,
                movement_modifier=1.0,
                special_effects={"yang_bonus": 5}
            ),
            WeatherEffect(
                name="雨天",
                description="细雨绵绵，阴气增长",
                qi_modifier=0.9,
                damage_modifier=0.8,
                movement_modifier=0.8,
                special_effects={"yin_bonus": 5, "water_enhance": True}
            ),
            WeatherEffect(
                name="暴风雨",
                description="雷电交加，威力倍增",
                qi_modifier=1.1,
                damage_modifier=1.5,
                movement_modifier=0.6,
                special_effects={"thunder_enhance": True, "random_damage": 2}
            ),
            WeatherEffect(
                name="雾天",
                description="迷雾重重，难辨方向",
                qi_modifier=0.8,
                damage_modifier=0.7,
                movement_modifier=0.5,
                special_effects={"accuracy_down": 0.3, "stealth_bonus": True}
            ),
            WeatherEffect(
                name="雪天",
                description="雪花纷飞，万物寂静",
                qi_modifier=0.7,
                damage_modifier=0.9,
                movement_modifier=0.4,
                special_effects={"freeze_chance": 0.2, "silence": True}
            )
        ]
    
    def setup_combo_system(self):
        """设置连击系统"""
        self.combo_patterns = {
            "五行相生": {
                "elements": ["wood", "fire", "earth", "metal", "water"],
                "bonus_multiplier": 2.0,
                "special_effect": "五行循环，威力倍增"
            },
            "阴阳调和": {
                "elements": ["yin", "yang"],
                "bonus_multiplier": 1.5,
                "special_effect": "阴阳平衡，恢复气血"
            },
            "八卦归一": {
                "trigrams": ["qian", "kun", "zhen", "xun", "kan", "li", "gen", "dui"],
                "bonus_multiplier": 3.0,
                "special_effect": "八卦合一，无敌状态"
            },
            "三才合德": {
                "elements": ["heaven", "earth", "human"],
                "bonus_multiplier": 1.8,
                "special_effect": "天地人三才，智慧大增"
            }
        }
    
    def setup_terrain_effects(self):
        """设置地形效果"""
        self.terrain_effects = {
            "mountain": {
                "name": "高山",
                "defense_bonus": 0.3,
                "movement_penalty": 0.5,
                "element_bonus": {"earth": 1.5}
            },
            "water": {
                "name": "江河",
                "qi_recovery": 2,
                "fire_weakness": 0.5,
                "element_bonus": {"water": 1.5}
            },
            "forest": {
                "name": "森林",
                "stealth_bonus": True,
                "wood_enhance": True,
                "element_bonus": {"wood": 1.5}
            },
            "desert": {
                "name": "沙漠",
                "fire_enhance": True,
                "water_weakness": 0.5,
                "element_bonus": {"fire": 1.5}
            },
            "plain": {
                "name": "平原",
                "movement_bonus": 1.5,
                "balanced": True,
                "element_bonus": {"all": 1.1}
            }
        }
    
    def calculate_combo_bonus(self, played_cards: List[Card], player: Player) -> Tuple[int, List[str]]:
        """计算连击奖励"""
        if len(played_cards) < 2:
            return 0, []
        
        bonus_damage = 0
        combo_effects = []
        
        # 检查五行相生
        elements = [card.element for card in played_cards if hasattr(card, 'element')]
        if self._check_wuxing_sequence(elements):
            bonus_damage += len(played_cards) * 5
            combo_effects.append("五行相生连击！")
        
        # 检查同卦连击
        trigrams = [card.trigram for card in played_cards if hasattr(card, 'trigram')]
        if len(set(trigrams)) == 1 and len(trigrams) >= 2:
            bonus_damage += len(trigrams) * 3
            combo_effects.append(f"{trigrams[0]}卦连击！")
        
        # 检查阴阳平衡
        yin_cards = sum(1 for card in played_cards if getattr(card, 'element', '') == 'yin')
        yang_cards = sum(1 for card in played_cards if getattr(card, 'element', '') == 'yang')
        if yin_cards > 0 and yang_cards > 0 and yin_cards == yang_cards:
            bonus_damage += 8
            combo_effects.append("阴阳调和连击！")
            # 恢复气值
            player.qi = min(100, player.qi + 5)
        
        return bonus_damage, combo_effects
    
    def _check_wuxing_sequence(self, elements: List[str]) -> bool:
        """检查五行相生序列"""
        wuxing_cycle = ["wood", "fire", "earth", "metal", "water"]
        
        if len(elements) < 2:
            return False
        
        for i in range(len(elements) - 1):
            current_idx = wuxing_cycle.index(elements[i]) if elements[i] in wuxing_cycle else -1
            next_idx = wuxing_cycle.index(elements[i + 1]) if elements[i + 1] in wuxing_cycle else -1
            
            if current_idx == -1 or next_idx == -1:
                return False
            
            if (current_idx + 1) % 5 != next_idx:
                return False
        
        return True
    
    def simulate_advanced_combat(self, attacker: Player, defender: Player, card: Card, game_state: GameState) -> Dict[str, Any]:
        """模拟高级战斗"""
        result = {
            "damage_dealt": 0,
            "effects_applied": [],
            "critical_hit": False,
            "blocked": False,
            "counter_attack": False
        }
        
        # 基础伤害计算
        base_damage = 0
        for effect in card.effects:
            if effect.type == "DAMAGE":
                base_damage += effect.amount
        
        # 位置加成
        attacker_pos = self.positional_system.get(attacker.position)
        if attacker_pos:
            base_damage = int(base_damage * (1 + attacker_pos.attack_bonus))
        
        # 防御计算
        defender_pos = self.positional_system.get(defender.position)
        defense_bonus = 0
        if defender_pos:
            defense_bonus = defender_pos.defense_bonus
        
        # 暴击判定
        critical_chance = 0.1
        if hasattr(attacker, 'yang_energy') and attacker.yang_energy > 70:
            critical_chance += 0.1
        
        if random.random() < critical_chance:
            base_damage = int(base_damage * 1.5)
            result["critical_hit"] = True
            result["effects_applied"].append("暴击！")
        
        # 格挡判定
        block_chance = defense_bonus
        if hasattr(defender, 'yin_energy') and defender.yin_energy > 70:
            block_chance += 0.1
        
        if random.random() < block_chance:
            base_damage = int(base_damage * 0.5)
            result["blocked"] = True
            result["effects_applied"].append("格挡！")
        
        # 反击判定
        if defender.health > attacker.health and random.random() < 0.15:
            result["counter_attack"] = True
            result["effects_applied"].append("反击！")
            attacker.health -= 2
        
        result["damage_dealt"] = max(1, base_damage)
        defender.health = max(0, defender.health - result["damage_dealt"])
        
        return result
    
    def apply_weather_effects(self, game_state: GameState, weather: WeatherEffect):
        """应用天气效果"""
        for player in game_state.players.values():
            # 气值修正
            if hasattr(player, 'qi'):
                qi_change = int(2 * (weather.qi_modifier - 1))
                player.qi = max(0, min(100, player.qi + qi_change))
            
            # 特殊效果
            for effect_name, effect_value in weather.special_effects.items():
                if effect_name == "yang_bonus" and hasattr(player, 'yang_energy'):
                    player.yang_energy = min(100, player.yang_energy + effect_value)
                elif effect_name == "yin_bonus" and hasattr(player, 'yin_energy'):
                    player.yin_energy = min(100, player.yin_energy + effect_value)
                elif effect_name == "random_damage":
                    if random.random() < 0.3:  # 30%概率受到随机伤害
                        player.health = max(0, player.health - effect_value)
    
    def generate_tactical_suggestions(self, player: Player, game_state: GameState) -> List[str]:
        """生成战术建议"""
        suggestions = []
        
        # 基于生命值的建议
        if player.health < 30:
            suggestions.append("🏥 生命值较低，建议使用治疗卡牌或防御策略")
        
        # 基于气值的建议
        if player.qi < 20:
            suggestions.append("🧘 气值不足，建议冥想恢复或使用低消耗卡牌")
        elif player.qi > 80:
            suggestions.append("⚡ 气值充沛，可以使用高消耗的强力卡牌")
        
        # 基于位置的建议
        current_pos = self.positional_system.get(player.position)
        if current_pos:
            if current_pos.attack_bonus > 0.1:
                suggestions.append(f"⚔️ 当前位置({current_pos.name})适合攻击")
            elif current_pos.defense_bonus > 0.1:
                suggestions.append(f"🛡️ 当前位置({current_pos.name})适合防御")
        
        # 基于阴阳平衡的建议
        if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
            balance_diff = abs(player.yin_energy - player.yang_energy)
            if balance_diff > 30:
                if player.yin_energy > player.yang_energy:
                    suggestions.append("☯️ 阴气过盛，建议使用阳性卡牌平衡")
                else:
                    suggestions.append("☯️ 阳气过盛，建议使用阴性卡牌平衡")
        
        # 基于手牌的建议
        if len(player.hand) > 7:
            suggestions.append("🎴 手牌过多，建议积极出牌")
        elif len(player.hand) < 3:
            suggestions.append("📚 手牌不足，建议抽牌或学习")
        
        return suggestions[:3]  # 最多返回3个建议
    
    def calculate_strategic_depth(self, game_state: GameState) -> StrategicDepth:
        """计算当前策略深度"""
        complexity_score = 0
        
        # 基于回合数
        complexity_score += min(game_state.turn * 2, 20)
        
        # 基于玩家状态复杂度
        for player in game_state.players.values():
            if hasattr(player, 'status_effects') and player.status_effects:
                complexity_score += len(player.status_effects) * 3
            
            if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
                balance_complexity = abs(player.yin_energy - player.yang_energy) / 10
                complexity_score += balance_complexity
        
        # 基于已使用的策略数量
        if hasattr(game_state, 'used_strategies'):
            complexity_score += len(game_state.used_strategies) * 5
        
        if complexity_score < 20:
            return StrategicDepth.BASIC
        elif complexity_score < 50:
            return StrategicDepth.INTERMEDIATE
        elif complexity_score < 80:
            return StrategicDepth.ADVANCED
        else:
            return StrategicDepth.MASTER
    
    def enhance_ai_decision_making(self, player: Player, available_actions: List[str], game_state: GameState) -> Dict[str, float]:
        """增强AI决策"""
        action_scores = {}
        
        for action in available_actions:
            score = 0.5  # 基础分数
            
            if action == "attack":
                # 攻击评分
                if player.health > 50:
                    score += 0.3
                if hasattr(player, 'yang_energy') and player.yang_energy > 60:
                    score += 0.2
                
                # 位置加成
                pos_advantage = self.positional_system.get(player.position)
                if pos_advantage and pos_advantage.attack_bonus > 0:
                    score += pos_advantage.attack_bonus
            
            elif action == "defend":
                # 防御评分
                if player.health < 40:
                    score += 0.4
                if hasattr(player, 'yin_energy') and player.yin_energy > 60:
                    score += 0.2
                
                # 位置加成
                pos_advantage = self.positional_system.get(player.position)
                if pos_advantage and pos_advantage.defense_bonus > 0:
                    score += pos_advantage.defense_bonus
            
            elif action == "meditate":
                # 冥想评分
                if player.qi < 30:
                    score += 0.5
                if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
                    balance_diff = abs(player.yin_energy - player.yang_energy)
                    if balance_diff > 20:
                        score += 0.3
            
            elif action == "move":
                # 移动评分
                current_pos = self.positional_system.get(player.position)
                if current_pos and current_pos.name == "太极中心":
                    score -= 0.2  # 中心位置通常不需要移动
                else:
                    score += 0.1
            
            action_scores[action] = max(0.1, min(1.0, score))
        
        return action_scores
    
    def generate_dynamic_events(self, game_state: GameState) -> List[Dict[str, Any]]:
        """生成动态事件"""
        events = []
        
        # 基于回合数生成事件
        if game_state.turn % 5 == 0:  # 每5回合一个大事件
            events.append({
                "type": "weather_change",
                "description": "天象变化",
                "weather": random.choice(self.weather_effects).name
            })
        
        if game_state.turn % 3 == 0:  # 每3回合一个小事件
            event_types = [
                {
                    "type": "qi_surge",
                    "description": "灵气涌动，所有玩家恢复5点气值",
                    "effect": "qi_bonus"
                },
                {
                    "type": "wisdom_enlightenment", 
                    "description": "智慧启发，所有玩家抽取1张卡牌",
                    "effect": "draw_card"
                },
                {
                    "type": "balance_shift",
                    "description": "阴阳转换，所有玩家的阴阳值发生变化",
                    "effect": "balance_change"
                }
            ]
            events.append(random.choice(event_types))
        
        return events

# 创建全局实例
enhanced_mechanics = EnhancedMechanics()