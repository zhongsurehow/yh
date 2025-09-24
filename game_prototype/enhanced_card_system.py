"""
增强的卡牌系统
支持连击、组合效果、动态卡牌生成等高级功能
"""

from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
import random
import json
from data_models import Card, Player, GameState, StatusEffect

class CardRarity(Enum):
    """卡牌稀有度"""
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"
    MYTHIC = "mythic"

class ComboType(Enum):
    """连击类型"""
    ELEMENT_CHAIN = "element_chain"  # 五行相生
    TRIGRAM_SYNC = "trigram_sync"    # 同卦连击
    YIN_YANG_BALANCE = "yin_yang_balance"  # 阴阳平衡
    STRATEGIC_COMBO = "strategic_combo"    # 策略连击

@dataclass
class ComboEffect:
    """连击效果"""
    name: str
    description: str
    bonus_damage: int
    special_effects: List[Dict[str, Any]]
    requirements: Dict[str, Any]

@dataclass
class EnhancedCard(Card):
    """增强卡牌类"""
    combo_potential: List[str] = field(default_factory=list)
    synergy_cards: List[str] = field(default_factory=list)
    counter_cards: List[str] = field(default_factory=list)
    dynamic_effects: List[Dict[str, Any]] = field(default_factory=list)
    upgrade_path: Optional[str] = None
    mastery_level: int = 0

class EnhancedCardSystem:
    """增强卡牌系统"""
    
    def __init__(self):
        self.initialize_system()
    
    def initialize_system(self):
        """初始化卡牌系统"""
        self.setup_combo_effects()
        self.setup_dynamic_cards()
        self.setup_card_synergies()
        
    def setup_combo_effects(self):
        """设置连击效果"""
        self.combo_effects = {
            "五行相生": ComboEffect(
                name="五行相生",
                description="木生火，火生土，土生金，金生水，水生木",
                bonus_damage=15,
                special_effects=[
                    {"type": "qi_recovery", "amount": 10},
                    {"type": "element_enhance", "duration": 2}
                ],
                requirements={"sequence": ["wood", "fire", "earth", "metal", "water"]}
            ),
            "阴阳调和": ComboEffect(
                name="阴阳调和",
                description="阴阳平衡，万物和谐",
                bonus_damage=8,
                special_effects=[
                    {"type": "balance_restore", "amount": 20},
                    {"type": "status_cleanse", "target": "self"}
                ],
                requirements={"yin_yang_balance": True}
            ),
            "八卦归一": ComboEffect(
                name="八卦归一",
                description="八卦合一，无极而太极",
                bonus_damage=25,
                special_effects=[
                    {"type": "invincible", "duration": 1},
                    {"type": "full_restore", "target": "self"}
                ],
                requirements={"all_trigrams": True}
            ),
            "三才合德": ComboEffect(
                name="三才合德",
                description="天地人三才，德合无疆",
                bonus_damage=12,
                special_effects=[
                    {"type": "wisdom_boost", "amount": 5},
                    {"type": "action_point_gain", "amount": 1}
                ],
                requirements={"elements": ["heaven", "earth", "human"]}
            )
        }
    
    def setup_dynamic_cards(self):
        """设置动态卡牌"""
        self.dynamic_card_templates = {
            "seasonal_cards": {
                "spring": {
                    "name": "春回大地",
                    "element": "wood",
                    "effects": [{"type": "HEAL", "amount": 5}, {"type": "DRAW_CARDS", "amount": 1}]
                },
                "summer": {
                    "name": "夏日炎炎",
                    "element": "fire", 
                    "effects": [{"type": "DAMAGE", "amount": 6, "target": "opponent"}]
                },
                "autumn": {
                    "name": "秋收冬藏",
                    "element": "metal",
                    "effects": [{"type": "GAIN_QI", "amount": 8}]
                },
                "winter": {
                    "name": "冬雪纷飞",
                    "element": "water",
                    "effects": [{"type": "FREEZE", "target": "all_opponents", "duration": 1}]
                }
            },
            "weather_cards": {
                "sunny": {
                    "name": "阳光普照",
                    "effects": [{"type": "YANG_BOOST", "amount": 10}]
                },
                "rainy": {
                    "name": "细雨绵绵",
                    "effects": [{"type": "YIN_BOOST", "amount": 10}]
                },
                "stormy": {
                    "name": "雷电交加",
                    "effects": [{"type": "RANDOM_DAMAGE", "min": 3, "max": 8}]
                }
            }
        }
    
    def setup_card_synergies(self):
        """设置卡牌协同效果"""
        self.card_synergies = {
            "qian_kun": {
                "cards": ["qian_card", "kun_card"],
                "effect": {
                    "name": "乾坤合德",
                    "description": "天地合德，阴阳调和",
                    "bonus": {"damage": 10, "heal": 5, "qi": 10}
                }
            },
            "zhen_xun": {
                "cards": ["zhen_card", "xun_card"],
                "effect": {
                    "name": "雷风相薄",
                    "description": "雷风激荡，威力倍增",
                    "bonus": {"damage": 8, "stun_chance": 0.3}
                }
            },
            "kan_li": {
                "cards": ["kan_card", "li_card"],
                "effect": {
                    "name": "水火既济",
                    "description": "水火调和，功德圆满",
                    "bonus": {"balance_restore": 15, "status_immunity": 1}
                }
            },
            "gen_dui": {
                "cards": ["gen_card", "dui_card"],
                "effect": {
                    "name": "山泽通气",
                    "description": "山泽通气，万物生长",
                    "bonus": {"qi_recovery": 12, "card_draw": 1}
                }
            }
        }
    
    def calculate_enhanced_combo(self, played_cards: List[Card], player: Player) -> Dict[str, Any]:
        """计算增强连击效果"""
        combo_result = {
            "combo_type": None,
            "bonus_damage": 0,
            "special_effects": [],
            "combo_name": "",
            "description": ""
        }
        
        if len(played_cards) < 2:
            return combo_result
        
        # 检查五行相生
        if self._check_wuxing_combo(played_cards):
            combo_effect = self.combo_effects["五行相生"]
            combo_result.update({
                "combo_type": "五行相生",
                "bonus_damage": combo_effect.bonus_damage,
                "special_effects": combo_effect.special_effects,
                "combo_name": combo_effect.name,
                "description": combo_effect.description
            })
        
        # 检查阴阳调和
        elif self._check_yinyang_combo(played_cards):
            combo_effect = self.combo_effects["阴阳调和"]
            combo_result.update({
                "combo_type": "阴阳调和",
                "bonus_damage": combo_effect.bonus_damage,
                "special_effects": combo_effect.special_effects,
                "combo_name": combo_effect.name,
                "description": combo_effect.description
            })
        
        # 检查卦象协同
        synergy_bonus = self._check_card_synergies(played_cards)
        if synergy_bonus:
            combo_result["bonus_damage"] += synergy_bonus.get("damage", 0)
            combo_result["special_effects"].extend(synergy_bonus.get("effects", []))
        
        return combo_result
    
    def _check_wuxing_combo(self, cards: List[Card]) -> bool:
        """检查五行相生连击"""
        elements = [getattr(card, 'element', '') for card in cards]
        wuxing_cycle = ["wood", "fire", "earth", "metal", "water"]
        
        if len(elements) < 2:
            return False
        
        # 检查是否按照五行相生顺序
        for i in range(len(elements) - 1):
            current_idx = wuxing_cycle.index(elements[i]) if elements[i] in wuxing_cycle else -1
            next_idx = wuxing_cycle.index(elements[i + 1]) if elements[i + 1] in wuxing_cycle else -1
            
            if current_idx == -1 or next_idx == -1:
                return False
            
            if (current_idx + 1) % 5 != next_idx:
                return False
        
        return True
    
    def _check_yinyang_combo(self, cards: List[Card]) -> bool:
        """检查阴阳调和连击"""
        yin_count = sum(1 for card in cards if getattr(card, 'element', '') == 'yin')
        yang_count = sum(1 for card in cards if getattr(card, 'element', '') == 'yang')
        
        return yin_count > 0 and yang_count > 0 and yin_count == yang_count
    
    def _check_card_synergies(self, cards: List[Card]) -> Optional[Dict[str, Any]]:
        """检查卡牌协同效果"""
        card_ids = [card.id for card in cards]
        
        for synergy_name, synergy_data in self.card_synergies.items():
            required_cards = synergy_data["cards"]
            if all(card_id in card_ids for card_id in required_cards):
                return synergy_data["effect"]["bonus"]
        
        return None
    
    def generate_dynamic_card(self, context: Dict[str, Any]) -> Optional[Card]:
        """根据上下文生成动态卡牌"""
        season = context.get("season", "spring")
        weather = context.get("weather", "sunny")
        player_state = context.get("player_state", {})
        
        # 根据季节生成卡牌
        if season in self.dynamic_card_templates["seasonal_cards"]:
            template = self.dynamic_card_templates["seasonal_cards"][season]
            
            card_data = {
                "id": f"dynamic_{season}_{random.randint(1000, 9999)}",
                "name": template["name"],
                "description": f"应时而生的{season}之力",
                "cost": random.randint(2, 4),
                "type": "dynamic",
                "rarity": "uncommon",
                "element": template["element"],
                "effects": template["effects"],
                "conditions": [],
                "flavor_text": f"顺应{season}之气，天人合一",
                "artwork": self._get_season_artwork(season),
                "sound_effect": season
            }
            
            return Card(**card_data)
        
        return None
    
    def _get_season_artwork(self, season: str) -> str:
        """获取季节对应的艺术图标"""
        season_artwork = {
            "spring": "🌸",
            "summer": "☀️", 
            "autumn": "🍂",
            "winter": "❄️"
        }
        return season_artwork.get(season, "🌟")
    
    def upgrade_card(self, card: Card, mastery_points: int) -> Optional[Card]:
        """升级卡牌"""
        if not hasattr(card, 'mastery_level'):
            card.mastery_level = 0
        
        if mastery_points >= 10:  # 需要10点熟练度升级
            card.mastery_level += 1
            
            # 增强卡牌效果
            for effect in card.effects:
                if effect.type == "DAMAGE":
                    effect.amount = int(effect.amount * 1.2)
                elif effect.type == "HEAL":
                    effect.amount = int(effect.amount * 1.2)
                elif effect.type == "DRAW_CARDS":
                    if effect.amount < 3:
                        effect.amount += 1
            
            # 降低消耗
            if card.cost > 1:
                card.cost = max(1, card.cost - 1)
            
            return card
        
        return None
    
    def get_card_recommendations(self, player: Player, game_state: GameState) -> List[str]:
        """获取卡牌推荐"""
        recommendations = []
        
        # 基于生命值推荐
        if player.health < 30:
            recommendations.append("推荐使用治疗类卡牌，如'坤为地'")
        
        # 基于气值推荐
        if player.qi < 20:
            recommendations.append("气值不足，推荐使用低消耗卡牌")
        elif player.qi > 80:
            recommendations.append("气值充沛，可以使用高消耗的强力卡牌")
        
        # 基于手牌组合推荐
        hand_elements = [getattr(card, 'element', '') for card in player.hand if hasattr(card, 'element')]
        if 'wood' in hand_elements and 'fire' in hand_elements:
            recommendations.append("可以尝试五行相生连击：木生火")
        
        # 基于阴阳平衡推荐
        if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
            if player.yin_energy > player.yang_energy + 20:
                recommendations.append("阴气过盛，建议使用阳性卡牌平衡")
            elif player.yang_energy > player.yin_energy + 20:
                recommendations.append("阳气过盛，建议使用阴性卡牌平衡")
        
        return recommendations[:3]  # 最多返回3个推荐
    
    def simulate_card_effect(self, card: Card, player: Player, target: Player, game_state: GameState) -> Dict[str, Any]:
        """模拟卡牌效果"""
        simulation_result = {
            "damage_dealt": 0,
            "healing_done": 0,
            "status_applied": [],
            "resources_changed": {},
            "success_probability": 1.0
        }
        
        for effect in card.effects:
            if effect.type == "DAMAGE":
                base_damage = effect.amount
                
                # 考虑元素克制
                if hasattr(card, 'element') and hasattr(target, 'resistances'):
                    resistance = target.resistances.get(card.element, 0)
                    base_damage = int(base_damage * (1 - resistance))
                
                simulation_result["damage_dealt"] += base_damage
            
            elif effect.type == "HEAL":
                simulation_result["healing_done"] += effect.amount
            
            elif effect.type == "DRAW_CARDS":
                simulation_result["resources_changed"]["cards"] = effect.amount
            
            elif effect.type == "GAIN_QI":
                simulation_result["resources_changed"]["qi"] = effect.amount
        
        return simulation_result

# 创建全局实例
enhanced_card_system = EnhancedCardSystem()