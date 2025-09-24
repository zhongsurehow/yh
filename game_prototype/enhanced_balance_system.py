"""
天机变游戏 - 增强平衡系统
基于易学原理和现代游戏设计理论的平衡机制
"""

import math
import random
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
from data_models import GameState, Player, Card

class BalanceMetric(Enum):
    """平衡度量指标"""
    POWER_LEVEL = "power_level"
    COST_EFFICIENCY = "cost_efficiency"
    STRATEGIC_VALUE = "strategic_value"
    SYNERGY_POTENTIAL = "synergy_potential"
    COUNTER_AVAILABILITY = "counter_availability"

@dataclass
class CardBalance:
    """卡牌平衡数据"""
    card_id: str
    power_score: float
    cost_efficiency: float
    usage_rate: float
    win_rate: float
    synergy_score: float
    balance_rating: str  # S, A, B, C, D

class EnhancedBalanceSystem:
    """增强平衡系统"""
    
    def __init__(self):
        self.balance_history = []
        self.card_statistics = {}
        self.meta_trends = {}
        
        # 易学平衡原则
        self.yijing_balance_principles = {
            "阴阳平衡": {"weight": 0.3, "description": "阴阳卡牌数量和效果平衡"},
            "五行相生": {"weight": 0.25, "description": "五行元素相互促进"},
            "五行相克": {"weight": 0.25, "description": "五行元素相互制约"},
            "八卦和谐": {"weight": 0.2, "description": "八卦位置效果平衡"}
        }
    
    def analyze_card_balance(self, card: Card, game_statistics: Dict) -> CardBalance:
        """分析单张卡牌的平衡性"""
        
        # 计算基础威力值
        power_score = self._calculate_power_score(card)
        
        # 计算成本效率
        cost_efficiency = power_score / max(1, card.cost)
        
        # 从统计数据获取使用率和胜率
        card_stats = game_statistics.get(card.id, {})
        usage_rate = card_stats.get("usage_rate", 0.0)
        win_rate = card_stats.get("win_rate", 0.5)
        
        # 计算协同效应分数
        synergy_score = self._calculate_synergy_score(card)
        
        # 综合评级
        balance_rating = self._calculate_balance_rating(
            power_score, cost_efficiency, usage_rate, win_rate, synergy_score
        )
        
        return CardBalance(
            card_id=card.id,
            power_score=power_score,
            cost_efficiency=cost_efficiency,
            usage_rate=usage_rate,
            win_rate=win_rate,
            synergy_score=synergy_score,
            balance_rating=balance_rating
        )
    
    def _calculate_power_score(self, card: Card) -> float:
        """计算卡牌威力分数"""
        base_score = 0.0
        
        for effect in card.effects:
            effect_type = effect.get("type", "")
            value = effect.get("amount", effect.get("value", 1))
            
            # 根据效果类型计算分数
            if effect_type == "DAMAGE":
                base_score += value * 1.5
            elif effect_type == "HEAL":
                base_score += value * 1.2
            elif effect_type == "DRAW_CARDS":
                base_score += value * 2.0
            elif effect_type == "GAIN_QI":
                base_score += value * 0.8
            elif effect_type == "APPLY_STATUS":
                duration = effect.get("duration", 1)
                base_score += value * duration * 1.0
            elif effect_type == "GAIN_ACTION_POINT":
                base_score += value * 3.0
            elif effect_type == "MODIFY_ATTRIBUTE":
                base_score += value * 1.0
        
        # 稀有度加成
        rarity_multiplier = {
            "common": 1.0,
            "uncommon": 1.2,
            "rare": 1.5,
            "epic": 2.0,
            "legendary": 2.5
        }
        
        rarity = getattr(card, 'rarity', 'common')
        base_score *= rarity_multiplier.get(rarity, 1.0)
        
        return base_score
    
    def _calculate_synergy_score(self, card: Card) -> float:
        """计算协同效应分数"""
        synergy_score = 0.0
        
        # 元素协同
        if hasattr(card, 'element'):
            synergy_score += 1.0
        
        # 卦象协同
        if hasattr(card, 'trigram'):
            synergy_score += 1.5
        
        # 特殊条件
        if hasattr(card, 'conditions') and card.conditions:
            synergy_score += len(card.conditions) * 0.5
        
        return synergy_score
    
    def _calculate_balance_rating(self, power_score: float, cost_efficiency: float, 
                                usage_rate: float, win_rate: float, synergy_score: float) -> str:
        """计算平衡评级"""
        
        # 综合分数计算
        composite_score = (
            power_score * 0.3 +
            cost_efficiency * 0.25 +
            (1.0 - abs(usage_rate - 0.15)) * 0.2 +  # 理想使用率15%
            (1.0 - abs(win_rate - 0.5)) * 0.15 +    # 理想胜率50%
            synergy_score * 0.1
        )
        
        # 评级划分
        if composite_score >= 4.5:
            return "S"
        elif composite_score >= 3.5:
            return "A"
        elif composite_score >= 2.5:
            return "B"
        elif composite_score >= 1.5:
            return "C"
        else:
            return "D"
    
    def suggest_balance_adjustments(self, card_balance: CardBalance) -> List[Dict[str, Any]]:
        """建议平衡调整"""
        suggestions = []
        
        # 成本效率过高
        if card_balance.cost_efficiency > 3.0:
            suggestions.append({
                "type": "cost_increase",
                "description": f"建议增加 {card_balance.card_id} 的成本",
                "current_efficiency": card_balance.cost_efficiency,
                "suggested_cost_multiplier": 1.2
            })
        
        # 成本效率过低
        elif card_balance.cost_efficiency < 1.0:
            suggestions.append({
                "type": "power_increase",
                "description": f"建议增强 {card_balance.card_id} 的效果",
                "current_efficiency": card_balance.cost_efficiency,
                "suggested_power_multiplier": 1.3
            })
        
        # 使用率过高
        if card_balance.usage_rate > 0.4:
            suggestions.append({
                "type": "nerf_required",
                "description": f"{card_balance.card_id} 使用率过高，需要削弱",
                "current_usage": card_balance.usage_rate,
                "target_usage": 0.2
            })
        
        # 使用率过低
        elif card_balance.usage_rate < 0.05:
            suggestions.append({
                "type": "buff_required",
                "description": f"{card_balance.card_id} 使用率过低，需要增强",
                "current_usage": card_balance.usage_rate,
                "target_usage": 0.15
            })
        
        # 胜率异常
        if card_balance.win_rate > 0.65:
            suggestions.append({
                "type": "win_rate_too_high",
                "description": f"{card_balance.card_id} 胜率过高，影响游戏平衡",
                "current_win_rate": card_balance.win_rate,
                "target_win_rate": 0.55
            })
        elif card_balance.win_rate < 0.35:
            suggestions.append({
                "type": "win_rate_too_low",
                "description": f"{card_balance.card_id} 胜率过低，需要改进",
                "current_win_rate": card_balance.win_rate,
                "target_win_rate": 0.45
            })
        
        return suggestions
    
    def analyze_meta_balance(self, all_cards: List[Card], game_statistics: Dict) -> Dict[str, Any]:
        """分析整体元游戏平衡"""
        
        card_balances = []
        for card in all_cards:
            balance = self.analyze_card_balance(card, game_statistics)
            card_balances.append(balance)
        
        # 元素分布分析
        element_distribution = self._analyze_element_distribution(all_cards)
        
        # 成本曲线分析
        cost_curve = self._analyze_cost_curve(all_cards)
        
        # 威力分布分析
        power_distribution = self._analyze_power_distribution(card_balances)
        
        # 阴阳平衡分析
        yinyang_balance = self._analyze_yinyang_balance(all_cards)
        
        return {
            "card_balances": card_balances,
            "element_distribution": element_distribution,
            "cost_curve": cost_curve,
            "power_distribution": power_distribution,
            "yinyang_balance": yinyang_balance,
            "overall_health": self._calculate_overall_health(card_balances),
            "recommendations": self._generate_meta_recommendations(card_balances)
        }
    
    def _analyze_element_distribution(self, cards: List[Card]) -> Dict[str, float]:
        """分析元素分布"""
        element_counts = {}
        total_cards = len(cards)
        
        for card in cards:
            element = getattr(card, 'element', 'neutral')
            element_counts[element] = element_counts.get(element, 0) + 1
        
        return {element: count / total_cards for element, count in element_counts.items()}
    
    def _analyze_cost_curve(self, cards: List[Card]) -> Dict[int, int]:
        """分析成本曲线"""
        cost_distribution = {}
        
        for card in cards:
            cost = card.cost
            cost_distribution[cost] = cost_distribution.get(cost, 0) + 1
        
        return cost_distribution
    
    def _analyze_power_distribution(self, card_balances: List[CardBalance]) -> Dict[str, float]:
        """分析威力分布"""
        power_scores = [cb.power_score for cb in card_balances]
        
        return {
            "mean": sum(power_scores) / len(power_scores),
            "min": min(power_scores),
            "max": max(power_scores),
            "std_dev": self._calculate_std_dev(power_scores)
        }
    
    def _analyze_yinyang_balance(self, cards: List[Card]) -> Dict[str, Any]:
        """分析阴阳平衡"""
        yin_cards = 0
        yang_cards = 0
        neutral_cards = 0
        
        for card in cards:
            element = getattr(card, 'element', 'neutral')
            if element in ['yin', '阴', 'water', 'earth']:
                yin_cards += 1
            elif element in ['yang', '阳', 'fire', 'metal']:
                yang_cards += 1
            else:
                neutral_cards += 1
        
        total = len(cards)
        return {
            "yin_ratio": yin_cards / total,
            "yang_ratio": yang_cards / total,
            "neutral_ratio": neutral_cards / total,
            "balance_score": 1.0 - abs((yin_cards - yang_cards) / total)
        }
    
    def _calculate_std_dev(self, values: List[float]) -> float:
        """计算标准差"""
        if not values:
            return 0.0
        
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return math.sqrt(variance)
    
    def _calculate_overall_health(self, card_balances: List[CardBalance]) -> float:
        """计算整体健康度"""
        if not card_balances:
            return 0.0
        
        # 评级分布
        rating_scores = {"S": 5, "A": 4, "B": 3, "C": 2, "D": 1}
        total_score = sum(rating_scores.get(cb.balance_rating, 1) for cb in card_balances)
        max_possible = len(card_balances) * 5
        
        return total_score / max_possible
    
    def _generate_meta_recommendations(self, card_balances: List[CardBalance]) -> List[str]:
        """生成元游戏建议"""
        recommendations = []
        
        # 统计各评级数量
        rating_counts = {}
        for cb in card_balances:
            rating_counts[cb.balance_rating] = rating_counts.get(cb.balance_rating, 0) + 1
        
        total_cards = len(card_balances)
        
        # D级卡牌过多
        if rating_counts.get("D", 0) / total_cards > 0.2:
            recommendations.append("D级卡牌比例过高，需要全面重新平衡")
        
        # S级卡牌过多
        if rating_counts.get("S", 0) / total_cards > 0.1:
            recommendations.append("S级卡牌过多，可能导致游戏失衡")
        
        # 理想分布建议
        if rating_counts.get("B", 0) / total_cards < 0.4:
            recommendations.append("建议增加B级平衡卡牌的比例")
        
        return recommendations

def apply_balance_adjustments(card: Card, adjustments: List[Dict[str, Any]]) -> Card:
    """应用平衡调整"""
    adjusted_card = card.model_copy()
    
    for adjustment in adjustments:
        adj_type = adjustment["type"]
        
        if adj_type == "cost_increase":
            multiplier = adjustment.get("suggested_cost_multiplier", 1.2)
            adjusted_card.cost = int(adjusted_card.cost * multiplier)
        
        elif adj_type == "power_increase":
            multiplier = adjustment.get("suggested_power_multiplier", 1.3)
            # 增强效果值
            for effect in adjusted_card.effects:
                if "amount" in effect:
                    effect["amount"] = int(effect["amount"] * multiplier)
                elif "value" in effect:
                    effect["value"] = int(effect["value"] * multiplier)
    
    return adjusted_card