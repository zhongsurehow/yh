"""
天机变游戏 - 深度易学系统
基于真实易学理论的游戏机制实现
"""

import random
import math
import time
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum
import json

class Trigram(Enum):
    """八卦"""
    QIAN = "乾"    # ☰ 天
    KUN = "坤"     # ☷ 地
    ZHEN = "震"    # ☳ 雷
    XUN = "巽"     # ☴ 风
    KAN = "坎"     # ☵ 水
    LI = "离"      # ☲火
    GEN = "艮"     # ☶ 山
    DUI = "兑"     # ☱ 泽

class WuXing(Enum):
    """五行"""
    WOOD = "木"    # 木
    FIRE = "火"    # 火
    EARTH = "土"   # 土
    METAL = "金"   # 金
    WATER = "水"   # 水

@dataclass
class Hexagram:
    """六十四卦"""
    number: int
    name: str
    upper_trigram: Trigram
    lower_trigram: Trigram
    description: str
    judgment: str
    image: str
    changing_lines: List[int]
    
class YijingOracle:
    """易经占卜系统"""
    
    # 六十四卦数据
    HEXAGRAMS = {
        1: Hexagram(1, "乾", Trigram.QIAN, Trigram.QIAN, "元亨利贞", 
                   "大哉乾元，万物资始，乃统天。云行雨施，品物流形。", 
                   "天行健，君子以自强不息。", []),
        2: Hexagram(2, "坤", Trigram.KUN, Trigram.KUN, "元亨，利牝马之贞",
                   "至哉坤元，万物资生，乃顺承天。", 
                   "地势坤，君子以厚德载物。", []),
        3: Hexagram(3, "屯", Trigram.ZHEN, Trigram.KAN, "元亨利贞，勿用有攸往",
                   "屯，刚柔始交而难生，动乎险中，大亨贞。", 
                   "云雷屯，君子以经纶。", []),
        4: Hexagram(4, "蒙", Trigram.GEN, Trigram.KAN, "亨，匪我求童蒙，童蒙求我",
                   "蒙，山下有险，险而止，蒙。", 
                   "山下出泉，蒙，君子以果行育德。", []),
        5: Hexagram(5, "需", Trigram.QIAN, Trigram.KAN, "有孚，光亨，贞吉",
                   "需，须也，险在前也。刚健而不陷，其义不困穷矣。", 
                   "云上于天，需，君子以饮食宴乐。", []),
        # ... 可以继续添加更多卦象
    }
    
    # 八卦属性
    TRIGRAM_ATTRIBUTES = {
        Trigram.QIAN: {"element": WuXing.METAL, "direction": "西北", "season": "秋冬之交", 
                      "nature": "刚健", "family": "父", "body": "头"},
        Trigram.KUN: {"element": WuXing.EARTH, "direction": "西南", "season": "夏秋之交", 
                     "nature": "柔顺", "family": "母", "body": "腹"},
        Trigram.ZHEN: {"element": WuXing.WOOD, "direction": "东", "season": "春", 
                      "nature": "动", "family": "长男", "body": "足"},
        Trigram.XUN: {"element": WuXing.WOOD, "direction": "东南", "season": "春夏之交", 
                     "nature": "入", "family": "长女", "body": "股"},
        Trigram.KAN: {"element": WuXing.WATER, "direction": "北", "season": "冬", 
                     "nature": "陷", "family": "中男", "body": "耳"},
        Trigram.LI: {"element": WuXing.FIRE, "direction": "南", "season": "夏", 
                    "nature": "丽", "family": "中女", "body": "目"},
        Trigram.GEN: {"element": WuXing.EARTH, "direction": "东北", "season": "冬春之交", 
                     "nature": "止", "family": "少男", "body": "手"},
        Trigram.DUI: {"element": WuXing.METAL, "direction": "西", "season": "秋", 
                     "nature": "悦", "family": "少女", "body": "口"}
    }
    
    # 五行相生相克
    WUXING_GENERATE = {
        WuXing.WOOD: WuXing.FIRE,
        WuXing.FIRE: WuXing.EARTH,
        WuXing.EARTH: WuXing.METAL,
        WuXing.METAL: WuXing.WATER,
        WuXing.WATER: WuXing.WOOD
    }
    
    WUXING_OVERCOME = {
        WuXing.WOOD: WuXing.EARTH,
        WuXing.FIRE: WuXing.METAL,
        WuXing.EARTH: WuXing.WATER,
        WuXing.METAL: WuXing.WOOD,
        WuXing.WATER: WuXing.FIRE
    }
    
    def __init__(self):
        self.divination_history = []
        self.current_time_factors = self._calculate_time_factors()
    
    def divine_action(self, player_id: str, action_type: str, game_state: Any) -> Dict[str, Any]:
        """为特定行动进行占卜"""
        # 1. 生成卦象
        hexagram = self._generate_hexagram(player_id, action_type, game_state)
        
        # 2. 解读卦象
        interpretation = self._interpret_hexagram(hexagram, action_type, game_state)
        
        # 3. 计算成功概率
        success_probability = self._calculate_success_probability(hexagram, action_type, game_state)
        
        # 4. 生成具体指导
        guidance = self._generate_action_guidance(hexagram, interpretation, action_type)
        
        # 5. 记录占卜历史
        divination_record = {
            "timestamp": time.time(),
            "player_id": player_id,
            "action_type": action_type,
            "hexagram": hexagram.name,
            "hexagram_number": hexagram.number,
            "interpretation": interpretation,
            "success_probability": success_probability,
            "guidance": guidance
        }
        self.divination_history.append(divination_record)
        
        return {
            "hexagram": hexagram.name,
            "hexagram_number": hexagram.number,
            "description": hexagram.description,
            "judgment": hexagram.judgment,
            "image": hexagram.image,
            "interpretation": interpretation,
            "success_probability": success_probability,
            "action_guidance": guidance,
            "changing_lines": hexagram.changing_lines
        }
    
    def _generate_hexagram(self, player_id: str, action_type: str, game_state: Any) -> Hexagram:
        """生成卦象"""
        # 基于多种因素生成卦象
        
        # 1. 时间因素
        time_seed = int(time.time()) % 64 + 1
        
        # 2. 玩家因素
        player_seed = hash(player_id) % 64 + 1
        
        # 3. 行动类型因素
        action_seed = hash(action_type) % 64 + 1
        
        # 4. 游戏状态因素
        state_seed = self._calculate_game_state_seed(game_state)
        
        # 5. 随机因素（模拟蓍草占卜的随机性）
        random_seed = random.randint(1, 64)
        
        # 综合计算卦象编号
        hexagram_number = ((time_seed + player_seed + action_seed + state_seed + random_seed) % 64) + 1
        
        # 生成变爻
        changing_lines = self._generate_changing_lines()
        
        # 获取卦象，如果不存在则使用默认卦象
        if hexagram_number in self.HEXAGRAMS:
            hexagram = self.HEXAGRAMS[hexagram_number]
        else:
            # 生成基本卦象结构
            upper_trigram = list(Trigram)[hexagram_number % 8]
            lower_trigram = list(Trigram)[(hexagram_number // 8) % 8]
            hexagram = Hexagram(
                number=hexagram_number,
                name=f"卦{hexagram_number}",
                upper_trigram=upper_trigram,
                lower_trigram=lower_trigram,
                description="待解",
                judgment="时运变化，需谨慎行事",
                image="象曰：君子以时行事",
                changing_lines=changing_lines
            )
        
        # 设置变爻
        hexagram.changing_lines = changing_lines
        
        return hexagram
    
    def _generate_changing_lines(self) -> List[int]:
        """生成变爻"""
        changing_lines = []
        for i in range(6):
            # 每一爻有1/4的概率成为变爻
            if random.random() < 0.25:
                changing_lines.append(i + 1)
        return changing_lines
    
    def _calculate_game_state_seed(self, game_state: Any) -> int:
        """计算游戏状态种子"""
        if not game_state:
            return 1
        
        try:
            # 基于游戏状态的各种因素计算种子
            turn_factor = getattr(game_state, 'turn', 1)
            phase_factor = hash(getattr(game_state, 'phase', 'main')) % 10
            season_factor = hash(getattr(game_state, 'season', '春')) % 10
            wuxing_factor = hash(getattr(game_state, 'wuxing', '木')) % 10
            
            return (turn_factor + phase_factor + season_factor + wuxing_factor) % 64 + 1
        except:
            return random.randint(1, 64)
    
    def _interpret_hexagram(self, hexagram: Hexagram, action_type: str, game_state: Any) -> str:
        """解读卦象"""
        interpretation_parts = []
        
        # 1. 基础卦象解读
        interpretation_parts.append(f"得{hexagram.name}卦，{hexagram.description}")
        
        # 2. 上下卦分析
        upper_attr = self.TRIGRAM_ATTRIBUTES[hexagram.upper_trigram]
        lower_attr = self.TRIGRAM_ATTRIBUTES[hexagram.lower_trigram]
        
        interpretation_parts.append(f"上{hexagram.upper_trigram.value}下{hexagram.lower_trigram.value}")
        interpretation_parts.append(f"上卦主{upper_attr['nature']}，下卦主{lower_attr['nature']}")
        
        # 3. 五行分析
        upper_element = upper_attr['element']
        lower_element = lower_attr['element']
        
        if upper_element == lower_element:
            interpretation_parts.append(f"上下同为{upper_element.value}，力量专一")
        elif self.WUXING_GENERATE[lower_element] == upper_element:
            interpretation_parts.append(f"{lower_element.value}生{upper_element.value}，势头向上")
        elif self.WUXING_OVERCOME[lower_element] == upper_element:
            interpretation_parts.append(f"{lower_element.value}克{upper_element.value}，需要调和")
        else:
            interpretation_parts.append(f"{lower_element.value}与{upper_element.value}相配，需观其变")
        
        # 4. 变爻分析
        if hexagram.changing_lines:
            interpretation_parts.append(f"有变爻于{hexagram.changing_lines}爻，变化在即")
        
        # 5. 针对行动类型的特殊解读
        action_interpretation = self._interpret_for_action(hexagram, action_type)
        if action_interpretation:
            interpretation_parts.append(action_interpretation)
        
        return "。".join(interpretation_parts) + "。"
    
    def _interpret_for_action(self, hexagram: Hexagram, action_type: str) -> str:
        """针对特定行动类型的解读"""
        action_interpretations = {
            "play_card": self._interpret_for_card_play(hexagram),
            "move": self._interpret_for_movement(hexagram),
            "meditate": self._interpret_for_meditation(hexagram),
            "study": self._interpret_for_study(hexagram),
            "attack": self._interpret_for_attack(hexagram),
            "defend": self._interpret_for_defense(hexagram)
        }
        
        return action_interpretations.get(action_type, "")
    
    def _interpret_for_card_play(self, hexagram: Hexagram) -> str:
        """出牌行动的解读"""
        if hexagram.upper_trigram == Trigram.QIAN:
            return "天时在上，出牌宜刚健果断"
        elif hexagram.upper_trigram == Trigram.KUN:
            return "地德在上，出牌宜柔顺应时"
        elif hexagram.upper_trigram == Trigram.ZHEN:
            return "雷动在上，出牌宜迅速决断"
        elif hexagram.upper_trigram == Trigram.LI:
            return "火明在上，出牌宜明察秋毫"
        else:
            return "观象而动，择机而发"
    
    def _interpret_for_movement(self, hexagram: Hexagram) -> str:
        """移动行动的解读"""
        if hexagram.lower_trigram == Trigram.ZHEN:
            return "下有雷动，移动正当其时"
        elif hexagram.lower_trigram == Trigram.GEN:
            return "下有山止，移动宜慎重考虑"
        elif hexagram.lower_trigram == Trigram.KAN:
            return "下有水险，移动需防陷阱"
        else:
            return "审时度势，择地而行"
    
    def _interpret_for_meditation(self, hexagram: Hexagram) -> str:
        """冥想行动的解读"""
        if hexagram.name in ["坤", "艮", "兑"]:
            return "卦象主静，冥想可得大益"
        elif hexagram.name in ["乾", "震", "离"]:
            return "卦象主动，冥想宜短不宜长"
        else:
            return "动静相宜，冥想可调和阴阳"
    
    def _interpret_for_study(self, hexagram: Hexagram) -> str:
        """学习行动的解读"""
        if hexagram.upper_trigram == Trigram.LI:
            return "离火在上，学习可得智慧之光"
        elif hexagram.lower_trigram == Trigram.GEN:
            return "艮山在下，学习需要坚实基础"
        else:
            return "博学笃行，知行合一"
    
    def _interpret_for_attack(self, hexagram: Hexagram) -> str:
        """攻击行动的解读"""
        if hexagram.upper_trigram == Trigram.QIAN and hexagram.lower_trigram == Trigram.QIAN:
            return "乾卦纯阳，攻击势如破竹"
        elif hexagram.upper_trigram == Trigram.ZHEN:
            return "雷动在上，攻击宜迅雷不及掩耳"
        elif hexagram.lower_trigram == Trigram.KAN:
            return "下有险阻，攻击需防反噬"
        else:
            return "兵者诡道，攻击需智勇双全"
    
    def _interpret_for_defense(self, hexagram: Hexagram) -> str:
        """防御行动的解读"""
        if hexagram.upper_trigram == Trigram.GEN:
            return "山在上，防御如山岳之固"
        elif hexagram.lower_trigram == Trigram.KUN:
            return "地在下，防御得厚德载物"
        else:
            return "守正待时，以静制动"
    
    def _calculate_success_probability(self, hexagram: Hexagram, action_type: str, game_state: Any) -> float:
        """计算成功概率"""
        base_probability = 0.5
        
        # 1. 基于卦象的基础概率
        if hexagram.name == "乾":
            base_probability = 0.8
        elif hexagram.name == "坤":
            base_probability = 0.7
        elif hexagram.name in ["屯", "蒙"]:
            base_probability = 0.4
        elif hexagram.name == "需":
            base_probability = 0.6
        
        # 2. 基于上下卦的调整
        upper_attr = self.TRIGRAM_ATTRIBUTES[hexagram.upper_trigram]
        lower_attr = self.TRIGRAM_ATTRIBUTES[hexagram.lower_trigram]
        
        # 五行相生增加成功率
        if self.WUXING_GENERATE[lower_attr['element']] == upper_attr['element']:
            base_probability += 0.1
        # 五行相克降低成功率
        elif self.WUXING_OVERCOME[lower_attr['element']] == upper_attr['element']:
            base_probability -= 0.1
        
        # 3. 基于变爻的调整
        if hexagram.changing_lines:
            # 变爻多表示变化大，不确定性增加
            change_factor = len(hexagram.changing_lines) * 0.05
            base_probability -= change_factor
        
        # 4. 基于行动类型的调整
        action_modifiers = {
            "play_card": 0.0,
            "move": -0.05,
            "meditate": 0.1,
            "study": 0.05,
            "attack": -0.1,
            "defend": 0.05
        }
        base_probability += action_modifiers.get(action_type, 0.0)
        
        # 5. 基于时间因素的调整
        time_modifier = self._calculate_time_modifier()
        base_probability += time_modifier
        
        # 确保概率在合理范围内
        return max(0.1, min(0.9, base_probability))
    
    def _calculate_time_modifier(self) -> float:
        """计算时间修正因子"""
        current_hour = time.localtime().tm_hour
        
        # 子时（23-1点）和午时（11-13点）为吉时
        if current_hour in [23, 0, 1, 11, 12, 13]:
            return 0.05
        # 卯时（5-7点）和酉时（17-19点）为平时
        elif current_hour in [5, 6, 7, 17, 18, 19]:
            return 0.0
        # 其他时间略减
        else:
            return -0.02
    
    def _generate_action_guidance(self, hexagram: Hexagram, interpretation: str, action_type: str) -> str:
        """生成行动指导"""
        guidance_templates = {
            "play_card": [
                "宜选择与当前卦象相应的卡牌",
                "出牌时机需要把握天时",
                "选择卡牌应考虑五行相配"
            ],
            "move": [
                "移动方向宜顺应卦象指示",
                "行动宜缓不宜急",
                "择地而行，避开险阻"
            ],
            "meditate": [
                "冥想时长宜适中",
                "心境需要平和",
                "调息养神，顺应自然"
            ],
            "study": [
                "学习内容宜与当前需求相配",
                "博学笃行，知行合一",
                "循序渐进，不可急躁"
            ],
            "attack": [
                "攻击时机需要精准把握",
                "兵者诡道，需要智谋",
                "攻击目标宜选择弱点"
            ],
            "defend": [
                "防御策略宜稳健",
                "以静制动，后发制人",
                "守正待时，不可妄动"
            ]
        }
        
        base_guidance = random.choice(guidance_templates.get(action_type, ["谨慎行事，顺应天时"]))
        
        # 基于卦象特点添加具体指导
        if hexagram.changing_lines:
            base_guidance += "，注意变化之机"
        
        if hexagram.upper_trigram == Trigram.QIAN:
            base_guidance += "，宜刚健果断"
        elif hexagram.upper_trigram == Trigram.KUN:
            base_guidance += "，宜柔顺应时"
        
        return base_guidance
    
    def _calculate_time_factors(self) -> Dict[str, Any]:
        """计算时间因素"""
        now = time.localtime()
        
        # 计算当前的时辰、节气等
        hour_branch = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"][now.tm_hour // 2]
        
        # 简化的节气计算
        month_to_season = {
            1: "冬", 2: "冬", 3: "春", 4: "春", 5: "春", 6: "夏",
            7: "夏", 8: "夏", 9: "秋", 10: "秋", 11: "秋", 12: "冬"
        }
        season = month_to_season[now.tm_mon]
        
        return {
            "hour_branch": hour_branch,
            "season": season,
            "day": now.tm_mday,
            "month": now.tm_mon
        }
    
    def get_hexagram_by_number(self, number: int) -> Optional[Hexagram]:
        """根据编号获取卦象"""
        return self.HEXAGRAMS.get(number)
    
    def get_divination_history(self, player_id: str = None) -> List[Dict[str, Any]]:
        """获取占卜历史"""
        if player_id:
            return [record for record in self.divination_history if record["player_id"] == player_id]
        return self.divination_history
    
    def analyze_fortune_trend(self, player_id: str) -> Dict[str, Any]:
        """分析运势趋势"""
        player_history = self.get_divination_history(player_id)
        
        if len(player_history) < 3:
            return {"trend": "平稳", "advice": "继续观察"}
        
        recent_probabilities = [record["success_probability"] for record in player_history[-5:]]
        avg_probability = sum(recent_probabilities) / len(recent_probabilities)
        
        if avg_probability > 0.7:
            trend = "上升"
            advice = "运势正佳，可积极行动"
        elif avg_probability > 0.5:
            trend = "平稳"
            advice = "运势平稳，稳中求进"
        else:
            trend = "下降"
            advice = "运势低迷，宜守不宜攻"
        
        return {
            "trend": trend,
            "average_probability": avg_probability,
            "advice": advice,
            "recent_hexagrams": [record["hexagram"] for record in player_history[-3:]]
        }

# 全局易学系统实例
yijing_oracle = YijingOracle()

def divine_action_guidance(player_id: str, action_type: str, game_state: Any) -> Dict[str, Any]:
    """为行动提供易学指导（全局函数）"""
    return yijing_oracle.divine_action(player_id, action_type, game_state)