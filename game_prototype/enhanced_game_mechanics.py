"""
天机变游戏 - 增强游戏机制系统
添加更多策略深度和复杂性
"""

import random
import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum

from data_models import Player, Card, GameState, StatusEffect
from authentic_yixue_system import AuthenticYixueSystem, WuxingElement, BaguaTrigram

class StrategicDepth(Enum):
    """策略深度等级"""
    BASIC = "basic"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    MASTER = "master"

class CombatPhase(Enum):
    """战斗阶段"""
    PREPARATION = "preparation"  # 准备阶段
    INITIATIVE = "initiative"    # 先手阶段
    MAIN_ACTION = "main_action"  # 主要行动
    RESPONSE = "response"        # 反应阶段
    RESOLUTION = "resolution"    # 结算阶段

class TerrainType(Enum):
    """地形类型"""
    MOUNTAIN = "mountain"    # 山地 - 增强土系
    WATER = "water"         # 水域 - 增强水系
    FOREST = "forest"       # 森林 - 增强木系
    DESERT = "desert"       # 沙漠 - 增强火系
    METAL = "metal"         # 金属 - 增强金系
    VOID = "void"           # 虚空 - 平衡所有元素

@dataclass
class ComboEffect:
    """连击效果"""
    name: str
    required_cards: List[str]
    bonus_damage: int
    special_effects: List[str]
    qi_cost_reduction: int = 0
    description: str = ""

@dataclass
class PositionalAdvantage:
    """位置优势"""
    position: str
    adjacent_positions: List[str]
    terrain_bonus: Dict[str, float]
    defensive_bonus: float
    movement_cost: int

@dataclass
class WeatherEffect:
    """天气效果"""
    name: str
    element_modifiers: Dict[str, float]
    duration: int
    special_rules: List[str]
    description: str

class EnhancedGameMechanics:
    """增强游戏机制系统"""
    
    def __init__(self):
        self.yixue_system = AuthenticYixueSystem()
        self.combo_effects = self._initialize_combo_effects()
        self.positional_system = self._initialize_positional_system()
        self.weather_effects = self._initialize_weather_effects()
        self.terrain_effects = self._initialize_terrain_effects()
        
        # 策略深度追踪
        self.strategy_depth = StrategicDepth.BASIC
        self.complexity_score = 0
        
    def _initialize_combo_effects(self) -> List[ComboEffect]:
        """初始化连击效果"""
        return [
            ComboEffect(
                name="乾坤合璧",
                required_cards=["乾卦", "坤卦"],
                bonus_damage=15,
                special_effects=["restore_qi", "cleanse_debuffs"],
                qi_cost_reduction=5,
                description="乾坤二卦合力，天地之威"
            ),
            ComboEffect(
                name="震巽风雷",
                required_cards=["震卦", "巽卦"],
                bonus_damage=12,
                special_effects=["chain_lightning", "speed_boost"],
                qi_cost_reduction=3,
                description="风雷激荡，势不可挡"
            ),
            ComboEffect(
                name="坎离水火",
                required_cards=["坎卦", "离卦"],
                bonus_damage=18,
                special_effects=["elemental_fusion", "penetrate_defense"],
                qi_cost_reduction=4,
                description="水火既济，阴阳调和"
            ),
            ComboEffect(
                name="艮兑山泽",
                required_cards=["艮卦", "兑卦"],
                bonus_damage=10,
                special_effects=["terrain_control", "resource_gain"],
                qi_cost_reduction=2,
                description="山泽通气，厚德载物"
            ),
            ComboEffect(
                name="五行循环",
                required_cards=["木系卡", "火系卡", "土系卡", "金系卡", "水系卡"],
                bonus_damage=25,
                special_effects=["elemental_mastery", "ultimate_power"],
                qi_cost_reduction=10,
                description="五行俱全，天道循环"
            )
        ]
    
    def _initialize_positional_system(self) -> Dict[str, PositionalAdvantage]:
        """初始化位置系统"""
        return {
            "center": PositionalAdvantage(
                position="center",
                adjacent_positions=["north", "south", "east", "west", "northeast", "northwest", "southeast", "southwest"],
                terrain_bonus={"all": 1.1},
                defensive_bonus=0.1,
                movement_cost=1
            ),
            "north": PositionalAdvantage(
                position="north",
                adjacent_positions=["center", "northeast", "northwest"],
                terrain_bonus={"water": 1.2, "metal": 1.1},
                defensive_bonus=0.15,
                movement_cost=2
            ),
            "south": PositionalAdvantage(
                position="south",
                adjacent_positions=["center", "southeast", "southwest"],
                terrain_bonus={"fire": 1.2, "wood": 1.1},
                defensive_bonus=0.05,
                movement_cost=1
            ),
            "east": PositionalAdvantage(
                position="east",
                adjacent_positions=["center", "northeast", "southeast"],
                terrain_bonus={"wood": 1.2, "fire": 1.1},
                defensive_bonus=0.08,
                movement_cost=1
            ),
            "west": PositionalAdvantage(
                position="west",
                adjacent_positions=["center", "northwest", "southwest"],
                terrain_bonus={"metal": 1.2, "water": 1.1},
                defensive_bonus=0.12,
                movement_cost=2
            ),
            "northeast": PositionalAdvantage(
                position="northeast",
                adjacent_positions=["north", "east", "center"],
                terrain_bonus={"earth": 1.15, "metal": 1.1},
                defensive_bonus=0.2,
                movement_cost=3
            ),
            "northwest": PositionalAdvantage(
                position="northwest",
                adjacent_positions=["north", "west", "center"],
                terrain_bonus={"earth": 1.15, "water": 1.1},
                defensive_bonus=0.2,
                movement_cost=3
            ),
            "southeast": PositionalAdvantage(
                position="southeast",
                adjacent_positions=["south", "east", "center"],
                terrain_bonus={"fire": 1.15, "wood": 1.1},
                defensive_bonus=0.1,
                movement_cost=2
            ),
            "southwest": PositionalAdvantage(
                position="southwest",
                adjacent_positions=["south", "west", "center"],
                terrain_bonus={"earth": 1.15, "fire": 1.1},
                defensive_bonus=0.15,
                movement_cost=2
            )
        }
    
    def _initialize_weather_effects(self) -> List[WeatherEffect]:
        """初始化天气效果"""
        return [
            WeatherEffect(
                name="晴空万里",
                element_modifiers={"fire": 1.2, "wood": 1.1, "water": 0.9},
                duration=3,
                special_rules=["increased_qi_regen", "enhanced_vision"],
                description="阳光普照，火木系法术威力增强"
            ),
            WeatherEffect(
                name="暴雨如注",
                element_modifiers={"water": 1.3, "wood": 1.1, "fire": 0.7, "earth": 0.9},
                duration=4,
                special_rules=["reduced_movement", "water_spells_cost_less"],
                description="大雨倾盆，水系法术威力大增"
            ),
            WeatherEffect(
                name="狂风呼啸",
                element_modifiers={"wood": 1.2, "metal": 1.1, "earth": 0.8},
                duration=2,
                special_rules=["increased_speed", "projectile_deflection"],
                description="疾风劲吹，木金系法术更加犀利"
            ),
            WeatherEffect(
                name="雷电交加",
                element_modifiers={"metal": 1.3, "water": 1.2, "earth": 0.8},
                duration=3,
                special_rules=["chain_lightning_chance", "metal_conductivity"],
                description="雷霆万钧，金水系法术威力倍增"
            ),
            WeatherEffect(
                name="大雾弥漫",
                element_modifiers={"water": 1.1, "all": 0.9},
                duration=5,
                special_rules=["reduced_accuracy", "stealth_bonus"],
                description="浓雾遮天，视野受限但利于隐蔽"
            ),
            WeatherEffect(
                name="地震山摇",
                element_modifiers={"earth": 1.4, "metal": 1.2, "wood": 0.7},
                duration=2,
                special_rules=["terrain_change", "stability_loss"],
                description="大地震动，土金系法术威力激增"
            )
        ]
    
    def _initialize_terrain_effects(self) -> Dict[str, Dict[str, Any]]:
        """初始化地形效果"""
        return {
            TerrainType.MOUNTAIN.value: {
                "element_bonus": {"earth": 1.3, "metal": 1.2},
                "movement_penalty": 0.5,
                "defensive_bonus": 0.2,
                "special_effects": ["high_ground_advantage", "avalanche_risk"]
            },
            TerrainType.WATER.value: {
                "element_bonus": {"water": 1.3, "wood": 1.1},
                "movement_penalty": 0.3,
                "defensive_bonus": 0.1,
                "special_effects": ["water_walking", "drowning_risk"]
            },
            TerrainType.FOREST.value: {
                "element_bonus": {"wood": 1.3, "earth": 1.1},
                "movement_penalty": 0.2,
                "defensive_bonus": 0.15,
                "special_effects": ["natural_camouflage", "entanglement"]
            },
            TerrainType.DESERT.value: {
                "element_bonus": {"fire": 1.3, "earth": 1.2},
                "movement_penalty": 0.4,
                "defensive_bonus": 0.05,
                "special_effects": ["heat_exhaustion", "sandstorm"]
            },
            TerrainType.METAL.value: {
                "element_bonus": {"metal": 1.4, "fire": 1.1},
                "movement_penalty": 0.1,
                "defensive_bonus": 0.25,
                "special_effects": ["conductivity", "magnetic_field"]
            },
            TerrainType.VOID.value: {
                "element_bonus": {"all": 1.0},
                "movement_penalty": 0.0,
                "defensive_bonus": 0.0,
                "special_effects": ["void_magic", "reality_distortion"]
            }
        }
    
    def calculate_combo_bonus(self, played_cards: List[Card], player: Player) -> Tuple[int, List[str]]:
        """计算连击奖励"""
        total_bonus = 0
        activated_effects = []
        
        card_names = [card.name for card in played_cards]
        card_elements = [card.element for card in played_cards]
        
        for combo in self.combo_effects:
            if self._check_combo_requirements(combo, card_names, card_elements):
                total_bonus += combo.bonus_damage
                activated_effects.extend(combo.special_effects)
                
                # 减少气消耗
                player.qi = min(100, player.qi + combo.qi_cost_reduction)
                
                # 增加策略深度分数
                self.complexity_score += 10
        
        return total_bonus, activated_effects
    
    def _check_combo_requirements(self, combo: ComboEffect, card_names: List[str], 
                                 card_elements: List[str]) -> bool:
        """检查连击需求"""
        if combo.name == "五行循环":
            # 检查是否包含所有五行元素
            required_elements = {"木", "火", "土", "金", "水"}
            return required_elements.issubset(set(card_elements))
        else:
            # 检查是否包含所需卡牌
            for required_card in combo.required_cards:
                if required_card not in card_names:
                    return False
            return True
    
    def calculate_positional_advantage(self, attacker_pos: str, defender_pos: str, 
                                     terrain: str = "void") -> Dict[str, float]:
        """计算位置优势"""
        advantages = {
            "damage_modifier": 1.0,
            "accuracy_modifier": 1.0,
            "defense_modifier": 1.0
        }
        
        if attacker_pos not in self.positional_system or defender_pos not in self.positional_system:
            return advantages
        
        attacker_advantage = self.positional_system[attacker_pos]
        defender_advantage = self.positional_system[defender_pos]
        
        # 高地优势
        if self._has_high_ground(attacker_pos, defender_pos):
            advantages["damage_modifier"] *= 1.15
            advantages["accuracy_modifier"] *= 1.1
        
        # 地形奖励
        terrain_effects = self.terrain_effects.get(terrain, {})
        if "element_bonus" in terrain_effects:
            # 这里可以根据攻击者的元素类型调整
            pass
        
        # 防御奖励
        advantages["defense_modifier"] *= (1 + defender_advantage.defensive_bonus)
        
        return advantages
    
    def _has_high_ground(self, attacker_pos: str, defender_pos: str) -> bool:
        """检查是否有高地优势"""
        high_ground_positions = ["northeast", "northwest", "north"]
        low_ground_positions = ["south", "southeast", "southwest"]
        
        return (attacker_pos in high_ground_positions and 
                defender_pos in low_ground_positions)
    
    def apply_weather_effects(self, game_state: GameState, current_weather: WeatherEffect) -> None:
        """应用天气效果"""
        for player in game_state.players.values():
            # 应用元素修正
            for element, modifier in current_weather.element_modifiers.items():
                if element == "all":
                    # 应用到所有元素
                    for elem in ["木", "火", "土", "金", "水"]:
                        if elem in player.elements:
                            player.elements[elem] = int(player.elements[elem] * modifier)
                elif element in player.elements:
                    player.elements[element] = int(player.elements[element] * modifier)
            
            # 应用特殊规则
            for rule in current_weather.special_rules:
                self._apply_weather_rule(player, rule)
    
    def _apply_weather_rule(self, player: Player, rule: str) -> None:
        """应用天气特殊规则"""
        if rule == "increased_qi_regen":
            player.qi = min(100, player.qi + 5)
        elif rule == "reduced_movement":
            # 添加移动限制状态效果
            movement_debuff = StatusEffect(
                name="移动受限",
                type="debuff",
                duration=1,
                effect_value=-1,
                description="受天气影响，移动能力下降"
            )
            player.status_effects.append(movement_debuff)
        elif rule == "stealth_bonus":
            # 添加隐蔽奖励
            stealth_buff = StatusEffect(
                name="雾中隐蔽",
                type="buff",
                duration=2,
                effect_value=15,
                description="大雾提供隐蔽加成"
            )
            player.status_effects.append(stealth_buff)
    
    def calculate_strategic_depth(self, game_state: GameState) -> StrategicDepth:
        """计算当前策略深度"""
        depth_score = 0
        
        # 基于复杂度分数
        depth_score += self.complexity_score
        
        # 基于游戏状态复杂性
        for player in game_state.players.values():
            depth_score += len(player.status_effects) * 2
            depth_score += len(player.hand) * 1
            depth_score += len([e for e in player.elements.values() if e > 0]) * 3
        
        # 基于回合数
        depth_score += game_state.turn * 2
        
        # 确定策略深度等级
        if depth_score < 20:
            return StrategicDepth.BASIC
        elif depth_score < 50:
            return StrategicDepth.INTERMEDIATE
        elif depth_score < 100:
            return StrategicDepth.ADVANCED
        else:
            return StrategicDepth.MASTER
    
    def generate_tactical_suggestions(self, player: Player, game_state: GameState) -> List[str]:
        """生成战术建议"""
        suggestions = []
        
        # 基于手牌分析
        if len(player.hand) > 5:
            suggestions.append("手牌较多，考虑使用连击组合")
        elif len(player.hand) < 3:
            suggestions.append("手牌不足，建议学习补充")
        
        # 基于气值分析
        if player.qi < 20:
            suggestions.append("气值偏低，建议冥想恢复")
        elif player.qi > 80:
            suggestions.append("气值充足，可以使用高消耗技能")
        
        # 基于位置分析
        if player.position == "center":
            suggestions.append("中心位置，攻守兼备")
        elif player.position in ["northeast", "northwest"]:
            suggestions.append("高地位置，适合远程攻击")
        
        # 基于元素平衡分析
        element_values = list(player.elements.values())
        if element_values and max(element_values) - min(element_values) > 20:
            suggestions.append("元素失衡，注意调和阴阳")
        
        # 基于状态效果分析
        debuff_count = len([e for e in player.status_effects if e.type == "debuff"])
        if debuff_count > 2:
            suggestions.append("负面状态较多，考虑净化")
        
        return suggestions
    
    def simulate_advanced_combat(self, attacker: Player, defender: Player, 
                                card: Card, game_state: GameState) -> Dict[str, Any]:
        """模拟高级战斗"""
        combat_result = {
            "base_damage": 0,
            "final_damage": 0,
            "special_effects": [],
            "positional_bonus": 0,
            "elemental_bonus": 0,
            "combo_bonus": 0,
            "critical_hit": False,
            "blocked": False
        }
        
        # 基础伤害
        base_damage = getattr(card, 'damage', 10)
        combat_result["base_damage"] = base_damage
        
        # 位置优势
        pos_advantages = self.calculate_positional_advantage(
            attacker.position, defender.position
        )
        positional_bonus = int(base_damage * (pos_advantages["damage_modifier"] - 1))
        combat_result["positional_bonus"] = positional_bonus
        
        # 元素奖励
        elemental_bonus = self._calculate_elemental_combat_bonus(attacker, card)
        combat_result["elemental_bonus"] = elemental_bonus
        
        # 暴击检查
        crit_chance = 0.1 + (attacker.yang - 50) * 0.002  # 阳气影响暴击率
        if random.random() < crit_chance:
            combat_result["critical_hit"] = True
            base_damage = int(base_damage * 1.5)
        
        # 格挡检查
        block_chance = 0.1 + (defender.yin - 50) * 0.002  # 阴气影响格挡率
        if random.random() < block_chance:
            combat_result["blocked"] = True
            base_damage = int(base_damage * 0.5)
        
        # 计算最终伤害
        final_damage = base_damage + positional_bonus + elemental_bonus
        final_damage = max(1, final_damage - defender.defense)  # 最少造成1点伤害
        
        combat_result["final_damage"] = final_damage
        
        return combat_result
    
    def _calculate_elemental_combat_bonus(self, player: Player, card: Card) -> int:
        """计算元素战斗奖励"""
        if not hasattr(card, 'element') or card.element not in player.elements:
            return 0
        
        element_power = player.elements.get(card.element, 0)
        return int(element_power * 0.2)  # 元素力量的20%作为伤害奖励
    
    def enhance_ai_decision_making(self, player: Player, available_actions: List[str], 
                                  game_state: GameState) -> Dict[str, float]:
        """增强AI决策制定"""
        action_scores = {}
        
        for action in available_actions:
            score = 50  # 基础分数
            
            # 基于策略深度调整
            current_depth = self.calculate_strategic_depth(game_state)
            if current_depth == StrategicDepth.MASTER:
                score += 20  # 高深度下更倾向于复杂操作
            
            # 基于位置优势调整
            if action == "move":
                best_position = self._find_best_position(player, game_state)
                if best_position != player.position:
                    score += 15
            
            # 基于手牌组合调整
            if action == "play_card" and len(player.hand) >= 2:
                combo_potential = self._evaluate_combo_potential(player.hand)
                score += combo_potential * 10
            
            # 基于资源状态调整
            if action == "meditate" and player.qi < 30:
                score += 25
            elif action == "study" and len(player.hand) < 3:
                score += 20
            
            action_scores[action] = score
        
        return action_scores
    
    def _find_best_position(self, player: Player, game_state: GameState) -> str:
        """寻找最佳位置"""
        best_position = player.position
        best_score = 0
        
        for position, advantage in self.positional_system.items():
            score = advantage.defensive_bonus * 100
            
            # 考虑地形奖励
            for element, bonus in advantage.terrain_bonus.items():
                if element == "all" or element in player.elements:
                    score += bonus * 50
            
            if score > best_score:
                best_score = score
                best_position = position
        
        return best_position
    
    def _evaluate_combo_potential(self, hand: List[Card]) -> float:
        """评估连击潜力"""
        card_names = [card.name for card in hand]
        card_elements = [card.element for card in hand]
        
        potential_score = 0
        
        for combo in self.combo_effects:
            if combo.name == "五行循环":
                unique_elements = set(card_elements)
                potential_score += len(unique_elements) * 0.2
            else:
                matching_cards = sum(1 for req in combo.required_cards if req in card_names)
                potential_score += matching_cards / len(combo.required_cards)
        
        return potential_score
    
    def generate_dynamic_events(self, game_state: GameState) -> List[Dict[str, Any]]:
        """生成动态事件"""
        events = []
        
        # 基于回合数生成事件
        if game_state.turn % 5 == 0:
            # 每5回合可能发生天气变化
            if random.random() < 0.3:
                new_weather = random.choice(self.weather_effects)
                events.append({
                    "type": "weather_change",
                    "weather": new_weather,
                    "message": f"天气变化：{new_weather.name}"
                })
        
        # 基于玩家状态生成事件
        for player in game_state.players.values():
            if player.health < 20 and random.random() < 0.2:
                events.append({
                    "type": "desperate_power",
                    "player_id": player.id,
                    "effect": "临死反击，攻击力翻倍",
                    "message": f"{player.name}陷入绝境，激发潜能！"
                })
        
        return events

# 全局实例
enhanced_mechanics = EnhancedGameMechanics()

def get_enhanced_mechanics() -> EnhancedGameMechanics:
    """获取增强游戏机制实例"""
    return enhanced_mechanics