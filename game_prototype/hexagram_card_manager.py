#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
64卦卡牌管理器
集成完整的64卦数据到游戏系统中
"""

import json
import os
import random
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from data_models import Card, Player, GameState

class HexagramCard(Card):
    """64卦卡牌类"""
    number: int = 0
    short_name: str = ""
    upper_trigram: str = ""
    lower_trigram: str = ""
    judgment: str = ""
    image: str = ""
    artwork: str = ""
    sound_effect: str = ""
    trigram_combination: str = ""
    wuxing_element: str = ""
    season_bonus: str = ""

class HexagramCardManager:
    """64卦卡牌管理器"""
    
    def __init__(self):
        self.hexagram_cards = {}
        self.card_sets = {}
        self.metadata = {}
        self.load_hexagram_data()
        
    def load_hexagram_data(self):
        """加载64卦数据"""
        try:
            base_dir = os.path.dirname(__file__)
            data_file = os.path.join(base_dir, "data/complete_64_hexagrams_full.json")
            if os.path.exists(data_file):
                with open(data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.hexagram_cards = data.get("hexagram_cards", {})
                    self.card_sets = data.get("card_sets", {})
                    self.metadata = data.get("metadata", {})
                    print(f"✅ 成功加载 {len(self.hexagram_cards)} 张64卦牌")
            else:
                print("⚠️ 64卦数据文件不存在，使用基础卡牌")
                self.load_basic_cards()
        except Exception as e:
            print(f"❌ 加载64卦数据失败: {e}")
            self.load_basic_cards()
    
    def load_basic_cards(self):
        """加载基础8卦牌作为后备"""
        try:
            base_dir = os.path.dirname(__file__)
            cards_path = os.path.join(base_dir, 'data/cards.json')
            with open(cards_path, 'r', encoding='utf-8') as f:
                cards_data = json.load(f).get('cards', {})
                # 转换基础卡牌格式
                for card_id, card_data in cards_data.items():
                    if card_data.get('type') == 'hexagram':
                        self.hexagram_cards[card_id] = card_data
                print(f"✅ 加载基础卡牌 {len(self.hexagram_cards)} 张")
        except Exception as e:
            print(f"❌ 加载基础卡牌失败: {e}")
    
    def get_card_by_id(self, card_id: str) -> Optional[Dict[str, Any]]:
        """根据ID获取卡牌"""
        return self.hexagram_cards.get(card_id)
    
    def get_card_by_number(self, number: int) -> Optional[Dict[str, Any]]:
        """根据卦序获取卦牌"""
        for card_data in self.hexagram_cards.values():
            if card_data.get('number') == number:
                return card_data
        return None
    
    def get_all_hexagrams(self) -> List[HexagramCard]:
        """获取所有64卦卡牌"""
        return [HexagramCard(**card) for card in self.hexagram_cards.values()]
    
    def get_cards_by_rarity(self, rarity: str) -> List[Dict[str, Any]]:
        """根据稀有度获取卡牌"""
        return [card for card in self.hexagram_cards.values() 
                if card.get('rarity') == rarity]
    
    def get_hexagrams_by_rarity(self, rarity: str) -> List[HexagramCard]:
        """根据稀有度获取64卦卡牌对象"""
        return [HexagramCard(**card) for card in self.hexagram_cards.values() 
                if card.get('rarity') == rarity]
    
    def get_cards_by_element(self, element: str) -> List[Dict[str, Any]]:
        """根据元素获取卡牌"""
        return [card for card in self.hexagram_cards.values() 
                if card.get('element') == element]
    
    def get_hexagrams_by_element(self, element: str) -> List[HexagramCard]:
        """根据元素获取64卦卡牌对象"""
        return [HexagramCard(**card) for card in self.hexagram_cards.values() 
                if card.get('element') == element]
    
    def get_cards_by_trigram(self, trigram: str) -> List[Dict[str, Any]]:
        """根据八卦获取相关卦牌"""
        return [card for card in self.hexagram_cards.values() 
                if card.get('upper_trigram') == trigram or card.get('lower_trigram') == trigram]
    
    def get_cards_by_wuxing(self, wuxing: str) -> List[Dict[str, Any]]:
        """根据五行获取卡牌"""
        return [card for card in self.hexagram_cards.values() 
                if card.get('wuxing_element') == wuxing]
    
    def get_seasonal_cards(self, season: str) -> List[Dict[str, Any]]:
        """获取季节相关卡牌"""
        season_map = {"春": "春", "夏": "夏", "秋": "秋", "冬": "冬"}
        target_season = season_map.get(season, season)
        return [card for card in self.hexagram_cards.values() 
                if card.get('season_bonus') == target_season]
    
    def create_starter_deck(self, difficulty: str = "normal") -> List[str]:
        """创建新手卡组"""
        starter_cards = []
        
        # 基础8卦各一张
        basic_trigrams = ["qian", "kun", "zhen", "xun", "kan", "li", "gen", "dui"]
        for trigram in basic_trigrams:
            # 找到对应的纯卦
            for card_id, card_data in self.hexagram_cards.items():
                if (card_data.get('upper_trigram') == trigram and 
                    card_data.get('lower_trigram') == trigram):
                    starter_cards.append(card_id)
                    break
        
        # 根据难度添加额外卡牌
        if difficulty == "easy":
            # 简单模式：多加一些常见卦
            common_cards = self.get_cards_by_rarity("common")
            starter_cards.extend([card['id'] for card in common_cards[:5]])
        elif difficulty == "hard":
            # 困难模式：只有基础8卦
            pass
        else:
            # 普通模式：加一些不常见卦
            uncommon_cards = self.get_cards_by_rarity("uncommon")
            starter_cards.extend([card['id'] for card in uncommon_cards[:3]])
        
        return starter_cards
    
    def generate_random_deck(self, size: int = 20, rarity_weights: Dict[str, float] = None) -> List[str]:
        """生成随机卡组"""
        if rarity_weights is None:
            rarity_weights = {
                "common": 0.4,
                "uncommon": 0.3,
                "rare": 0.2,
                "legendary": 0.1
            }
        
        deck = []
        all_cards = list(self.hexagram_cards.keys())
        
        for _ in range(size):
            # 根据稀有度权重选择
            rarity = random.choices(
                list(rarity_weights.keys()),
                weights=list(rarity_weights.values())
            )[0]
            
            rarity_cards = self.get_cards_by_rarity(rarity)
            if rarity_cards:
                card = random.choice(rarity_cards)
                deck.append(card['id'])
            else:
                # 如果该稀有度没有卡牌，随机选择
                deck.append(random.choice(all_cards))
        
        return deck
    
    def check_card_synergy(self, card_ids: List[str]) -> List[Dict[str, Any]]:
        """检查卡牌协同效果"""
        synergies = []
        
        # 检查五行相生
        wuxing_elements = []
        for card_id in card_ids:
            card = self.get_card_by_id(card_id)
            if card and card.get('wuxing_element'):
                wuxing_elements.append(card['wuxing_element'])
        
        if self._check_wuxing_cycle(wuxing_elements):
            synergies.append({
                "type": "wuxing_cycle",
                "name": "五行相生",
                "description": "五行循环，威力倍增",
                "bonus": {"damage": 20, "qi": 15}
            })
        
        # 检查阴阳平衡
        yang_count = sum(1 for card_id in card_ids 
                        if self.get_card_by_id(card_id) and 
                        self.get_card_by_id(card_id).get('element') == 'yang')
        yin_count = len(card_ids) - yang_count
        
        if abs(yang_count - yin_count) <= 1 and len(card_ids) >= 4:
            synergies.append({
                "type": "yin_yang_balance",
                "name": "阴阳调和",
                "description": "阴阳平衡，万物和谐",
                "bonus": {"heal": 10, "balance": 20}
            })
        
        # 检查八卦齐全
        trigrams = set()
        for card_id in card_ids:
            card = self.get_card_by_id(card_id)
            if card:
                trigrams.add(card.get('upper_trigram'))
                trigrams.add(card.get('lower_trigram'))
        
        if len(trigrams) >= 8:
            synergies.append({
                "type": "eight_trigrams",
                "name": "八卦归一",
                "description": "八卦齐全，无极而太极",
                "bonus": {"ultimate": True, "invincible": 1}
            })
        
        return synergies
    
    def _check_wuxing_cycle(self, elements: List[str]) -> bool:
        """检查五行相生循环"""
        wuxing_cycle = ["木", "火", "土", "金", "水"]
        unique_elements = list(set(elements))
        
        # 检查是否包含完整的五行循环
        if len(unique_elements) >= 5:
            return all(element in unique_elements for element in wuxing_cycle)
        
        # 检查是否包含部分相生序列
        if len(unique_elements) >= 3:
            for i in range(len(wuxing_cycle)):
                sequence = [wuxing_cycle[i], wuxing_cycle[(i+1)%5], wuxing_cycle[(i+2)%5]]
                if all(element in unique_elements for element in sequence):
                    return True
        
        return False
    
    def get_card_recommendations(self, player_deck: List[str], game_state: GameState) -> List[Dict[str, Any]]:
        """获取卡牌推荐"""
        recommendations = []
        
        # 分析当前卡组
        deck_analysis = self.analyze_deck(player_deck)
        
        # 推荐缺失的元素
        missing_elements = []
        if deck_analysis['yang_count'] < deck_analysis['yin_count']:
            missing_elements.append('yang')
        elif deck_analysis['yin_count'] < deck_analysis['yang_count']:
            missing_elements.append('yin')
        
        for element in missing_elements:
            element_cards = self.get_cards_by_element(element)
            if element_cards:
                card = random.choice(element_cards)
                recommendations.append({
                    "card": card,
                    "reason": f"平衡{element}元素",
                    "priority": "high"
                })
        
        # 推荐协同卡牌
        for card_id in player_deck:
            card = self.get_card_by_id(card_id)
            if card:
                # 推荐同五行卡牌
                wuxing = card.get('wuxing_element')
                if wuxing:
                    wuxing_cards = self.get_cards_by_wuxing(wuxing)
                    if wuxing_cards:
                        synergy_card = random.choice(wuxing_cards)
                        if synergy_card['id'] not in player_deck:
                            recommendations.append({
                                "card": synergy_card,
                                "reason": f"与{card['name']}形成五行协同",
                                "priority": "medium"
                            })
        
        return recommendations[:5]  # 返回前5个推荐
    
    def analyze_deck(self, deck: List[str]) -> Dict[str, Any]:
        """分析卡组构成"""
        analysis = {
            "total_cards": len(deck),
            "yang_count": 0,
            "yin_count": 0,
            "rarity_distribution": {},
            "wuxing_distribution": {},
            "trigram_coverage": set(),
            "average_cost": 0,
            "synergy_potential": 0
        }
        
        total_cost = 0
        for card_id in deck:
            card = self.get_card_by_id(card_id)
            if card:
                # 统计阴阳
                element = card.get('element', 'neutral')
                if element == 'yang':
                    analysis['yang_count'] += 1
                elif element == 'yin':
                    analysis['yin_count'] += 1
                
                # 统计稀有度
                rarity = card.get('rarity', 'common')
                analysis['rarity_distribution'][rarity] = analysis['rarity_distribution'].get(rarity, 0) + 1
                
                # 统计五行
                wuxing = card.get('wuxing_element', '无')
                analysis['wuxing_distribution'][wuxing] = analysis['wuxing_distribution'].get(wuxing, 0) + 1
                
                # 统计八卦覆盖
                analysis['trigram_coverage'].add(card.get('upper_trigram'))
                analysis['trigram_coverage'].add(card.get('lower_trigram'))
                
                # 累计成本
                total_cost += card.get('cost', 0)
        
        if deck:
            analysis['average_cost'] = total_cost / len(deck)
        
        # 计算协同潜力
        analysis['synergy_potential'] = len(self.check_card_synergy(deck))
        analysis['trigram_coverage'] = len(analysis['trigram_coverage'])
        
        return analysis
    
    def get_all_cards(self) -> Dict[str, Any]:
        """获取所有卡牌"""
        return self.hexagram_cards
    
    def get_card_sets(self) -> Dict[str, Any]:
        """获取卡牌集合"""
        return self.card_sets
    
    def get_metadata(self) -> Dict[str, Any]:
        """获取元数据"""
        return self.metadata
    
    def search_cards(self, query: str) -> List[Dict[str, Any]]:
        """搜索卡牌"""
        results = []
        query_lower = query.lower()
        
        for card in self.hexagram_cards.values():
            # 搜索名称、描述、卦辞等
            searchable_text = f"{card.get('name', '')} {card.get('short_name', '')} {card.get('description', '')} {card.get('judgment', '')} {card.get('flavor_text', '')}".lower()
            
            if query_lower in searchable_text:
                results.append(card)
        
        return results
    
    def get_hexagram_by_number(self, number: int) -> Optional[HexagramCard]:
        """根据卦序号获取64卦"""
        for card_data in self.hexagram_cards.values():
            if card_data.get('number') == number:
                return HexagramCard(**card_data)
        return None
    
    def check_deck_synergies(self, deck: List[HexagramCard]) -> Dict[str, Any]:
        """检查套牌协同效应"""
        synergies = {
            "wuxing_cycles": 0,
            "yin_yang_balance": 0,
            "trigram_pairs": 0,
            "element_harmony": 0
        }
        
        if not deck:
            return synergies
        
        # 统计五行分布
        wuxing_count = {}
        yin_count = 0
        yang_count = 0
        
        for card in deck:
            # 五行统计
            wuxing = getattr(card, 'wuxing_element', '无')
            wuxing_count[wuxing] = wuxing_count.get(wuxing, 0) + 1
            
            # 阴阳统计
            element = getattr(card, 'element', 'neutral')
            if element == 'yin':
                yin_count += 1
            elif element == 'yang':
                yang_count += 1
        
        # 计算阴阳平衡
        total_cards = len(deck)
        if total_cards > 0:
            balance_ratio = abs(yin_count - yang_count) / total_cards
            synergies["yin_yang_balance"] = max(0, 1 - balance_ratio)
        
        # 计算五行循环
        wuxing_elements = ['木', '火', '土', '金', '水']
        present_elements = [elem for elem in wuxing_elements if wuxing_count.get(elem, 0) > 0]
        synergies["wuxing_cycles"] = len(present_elements) / len(wuxing_elements)
        
        return synergies

    def get_changed_hexagram(self, hexagram_number: int, changing_lines: List[int]) -> Optional[int]:
        """获取变卦"""
        if not (1 <= hexagram_number <= 64):
            return None

        # This is a simplified implementation. A real implementation would need a full mapping.
        # For now, we'll just implement the changes for the first two hexagrams.
        if hexagram_number == 1 and changing_lines == [6]:
            return 44 # 乾为天 -> 天风姤
        elif hexagram_number == 2 and changing_lines == [1, 6]:
            return 7 # 坤为地 -> 地水师

        return None

# 创建全局实例
hexagram_manager = HexagramCardManager()