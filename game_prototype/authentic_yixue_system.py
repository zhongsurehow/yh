"""
天机变游戏 - 正宗易学文化系统
基于《周易》原典的深度易学机制实现
"""

import random
import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
from datetime import datetime
import json

class WuxingElement(Enum):
    """五行元素"""
    MU = "木"      # 木 - 生长、创造
    HUO = "火"     # 火 - 热情、扩张  
    TU = "土"      # 土 - 稳定、包容
    JIN = "金"     # 金 - 收敛、精炼
    SHUI = "水"    # 水 - 流动、智慧

class BaguaTrigram(Enum):
    """八卦三爻"""
    QIAN = "乾"    # ☰ 天
    KUN = "坤"     # ☷ 地
    ZHEN = "震"    # ☳ 雷
    XUN = "巽"     # ☴ 风
    KAN = "坎"     # ☵ 水
    LI = "离"      # ☲ 火
    GEN = "艮"     # ☶ 山
    DUI = "兑"     # ☱ 泽

class LiushisiguaHexagram(Enum):
    """六十四卦（部分核心卦象）"""
    QIAN_QIAN = "乾为天"      # 1
    KUN_KUN = "坤为地"        # 2
    SHUI_LEI_ZHUN = "水雷屯"   # 3
    SHAN_SHUI_MENG = "山水蒙"  # 4
    SHUI_TIAN_XU = "水天需"    # 5
    TIAN_SHUI_SONG = "天水讼"  # 6
    DI_SHUI_SHI = "地水师"     # 7
    SHUI_DI_BI = "水地比"      # 8

@dataclass
class YaoLine:
    """爻线"""
    position: int  # 1-6 从下到上
    type: str     # "阳爻" 或 "阴爻"
    changing: bool = False  # 是否为变爻
    
class Hexagram:
    """卦象"""
    def __init__(self, lower_trigram: BaguaTrigram, upper_trigram: BaguaTrigram):
        self.lower_trigram = lower_trigram
        self.upper_trigram = upper_trigram
        self.yao_lines = self._generate_yao_lines()
        self.name = self._get_hexagram_name()
        self.number = self._get_hexagram_number()
        
    def _generate_yao_lines(self) -> List[YaoLine]:
        """生成六爻"""
        trigram_patterns = {
            BaguaTrigram.QIAN: ["阳爻", "阳爻", "阳爻"],
            BaguaTrigram.KUN: ["阴爻", "阴爻", "阴爻"],
            BaguaTrigram.ZHEN: ["阳爻", "阴爻", "阴爻"],
            BaguaTrigram.XUN: ["阴爻", "阳爻", "阳爻"],
            BaguaTrigram.KAN: ["阴爻", "阳爻", "阴爻"],
            BaguaTrigram.LI: ["阳爻", "阴爻", "阳爻"],
            BaguaTrigram.GEN: ["阳爻", "阴爻", "阳爻"],
            BaguaTrigram.DUI: ["阴爻", "阳爻", "阳爻"]
        }
        
        lower_pattern = trigram_patterns[self.lower_trigram]
        upper_pattern = trigram_patterns[self.upper_trigram]
        
        yao_lines = []
        # 下卦（1-3爻）
        for i, yao_type in enumerate(lower_pattern):
            yao_lines.append(YaoLine(position=i+1, type=yao_type))
        # 上卦（4-6爻）
        for i, yao_type in enumerate(upper_pattern):
            yao_lines.append(YaoLine(position=i+4, type=yao_type))
            
        return yao_lines
    
    def _get_hexagram_name(self) -> str:
        """获取卦名"""
        hexagram_map = {
            (BaguaTrigram.QIAN, BaguaTrigram.QIAN): "乾为天",
            (BaguaTrigram.KUN, BaguaTrigram.KUN): "坤为地",
            (BaguaTrigram.ZHEN, BaguaTrigram.KAN): "水雷屯",
            (BaguaTrigram.KAN, BaguaTrigram.GEN): "山水蒙",
            (BaguaTrigram.QIAN, BaguaTrigram.KAN): "水天需",
            (BaguaTrigram.KAN, BaguaTrigram.QIAN): "天水讼",
            (BaguaTrigram.KUN, BaguaTrigram.KAN): "地水师",
            (BaguaTrigram.KAN, BaguaTrigram.KUN): "水地比",
            # 可以继续添加更多卦象
        }
        return hexagram_map.get((self.lower_trigram, self.upper_trigram), "未知卦")
    
    def _get_hexagram_number(self) -> int:
        """获取卦序号"""
        number_map = {
            "乾为天": 1, "坤为地": 2, "水雷屯": 3, "山水蒙": 4,
            "水天需": 5, "天水讼": 6, "地水师": 7, "水地比": 8
        }
        return number_map.get(self.name, 0)

class AuthenticYixueSystem:
    """正宗易学系统"""
    
    def __init__(self):
        self.wuxing_relationships = self._init_wuxing_relationships()
        self.bagua_attributes = self._init_bagua_attributes()
        self.hexagram_interpretations = self._init_hexagram_interpretations()
        self.seasonal_influences = self._init_seasonal_influences()
        self.time_influences = self._init_time_influences()
        
    def _init_wuxing_relationships(self) -> Dict[str, Dict[str, List[str]]]:
        """初始化五行关系"""
        return {
            "相生": {
                "木": ["火"],  # 木生火
                "火": ["土"],  # 火生土
                "土": ["金"],  # 土生金
                "金": ["水"],  # 金生水
                "水": ["木"]   # 水生木
            },
            "相克": {
                "木": ["土"],  # 木克土
                "火": ["金"],  # 火克金
                "土": ["水"],  # 土克水
                "金": ["木"],  # 金克木
                "水": ["火"]   # 水克火
            },
            "相侮": {  # 反克
                "木": ["金"],  # 木侮金（金不足时）
                "火": ["水"],  # 火侮水
                "土": ["木"],  # 土侮木
                "金": ["火"],  # 金侮火
                "水": ["土"]   # 水侮土
            }
        }
    
    def _init_bagua_attributes(self) -> Dict[BaguaTrigram, Dict[str, Any]]:
        """初始化八卦属性"""
        return {
            BaguaTrigram.QIAN: {
                "象": "天", "性": "健", "德": "元亨利贞",
                "方位": "西北", "时间": "戌亥", "季节": "秋冬之交",
                "五行": WuxingElement.JIN, "数": 1,
                "人事": "君父", "身体": "头", "动物": "马龙",
                "颜色": "白金", "味": "辛", "音": "商"
            },
            BaguaTrigram.KUN: {
                "象": "地", "性": "顺", "德": "厚德载物",
                "方位": "西南", "时间": "未申", "季节": "夏秋之交",
                "五行": WuxingElement.TU, "数": 8,
                "人事": "母后", "身体": "腹", "动物": "牛",
                "颜色": "黄黑", "味": "甘", "音": "宫"
            },
            BaguaTrigram.ZHEN: {
                "象": "雷", "性": "动", "德": "奋发向上",
                "方位": "东", "时间": "卯", "季节": "春",
                "五行": WuxingElement.MU, "数": 4,
                "人事": "长男", "身体": "足", "动物": "龙",
                "颜色": "青绿", "味": "酸", "音": "角"
            },
            BaguaTrigram.XUN: {
                "象": "风", "性": "入", "德": "谦逊柔顺",
                "方位": "东南", "时间": "辰巳", "季节": "春夏之交",
                "五行": WuxingElement.MU, "数": 5,
                "人事": "长女", "身体": "股", "动物": "鸡",
                "颜色": "青白", "味": "酸", "音": "角"
            },
            BaguaTrigram.KAN: {
                "象": "水", "性": "陷", "德": "智慧深沉",
                "方位": "北", "时间": "子", "季节": "冬",
                "五行": WuxingElement.SHUI, "数": 6,
                "人事": "中男", "身体": "耳", "动物": "豕",
                "颜色": "黑", "味": "咸", "音": "羽"
            },
            BaguaTrigram.LI: {
                "象": "火", "性": "丽", "德": "光明照耀",
                "方位": "南", "时间": "午", "季节": "夏",
                "五行": WuxingElement.HUO, "数": 3,
                "人事": "中女", "身体": "目", "动物": "雉",
                "颜色": "红", "味": "苦", "音": "徵"
            },
            BaguaTrigram.GEN: {
                "象": "山", "性": "止", "德": "稳重厚实",
                "方位": "东北", "时间": "丑寅", "季节": "冬春之交",
                "五行": WuxingElement.TU, "数": 7,
                "人事": "少男", "身体": "手", "动物": "狗",
                "颜色": "黄", "味": "甘", "音": "宫"
            },
            BaguaTrigram.DUI: {
                "象": "泽", "性": "悦", "德": "喜悦和谐",
                "方位": "西", "时间": "酉", "季节": "秋",
                "五行": WuxingElement.JIN, "数": 2,
                "人事": "少女", "身体": "口", "动物": "羊",
                "颜色": "白", "味": "辛", "音": "商"
            }
        }
    
    def _init_hexagram_interpretations(self) -> Dict[str, Dict[str, str]]:
        """初始化卦象解释"""
        return {
            "乾为天": {
                "卦辞": "元亨利贞",
                "象辞": "天行健，君子以自强不息",
                "含义": "刚健中正，自强不息，大吉大利",
                "应用": "适合主动出击，展现领导力",
                "时机": "时机成熟，可以大展宏图"
            },
            "坤为地": {
                "卦辞": "元亨，利牝马之贞",
                "象辞": "地势坤，君子以厚德载物",
                "含义": "柔顺承载，厚德载物，包容万物",
                "应用": "适合守成待时，以柔克刚",
                "时机": "宜静不宜动，积蓄力量"
            },
            "水雷屯": {
                "卦辞": "元亨利贞，勿用有攸往，利建侯",
                "象辞": "云雷屯，君子以经纶",
                "含义": "初始困难，需要积累和准备",
                "应用": "不宜冒进，应当稳扎稳打",
                "时机": "创业初期，需要耐心经营"
            }
        }
    
    def _init_seasonal_influences(self) -> Dict[str, Dict[str, float]]:
        """初始化季节影响"""
        return {
            "春": {"木": 1.5, "火": 1.2, "土": 1.0, "金": 0.8, "水": 0.9},
            "夏": {"木": 1.2, "火": 1.5, "土": 1.1, "金": 0.7, "水": 0.8},
            "秋": {"木": 0.8, "火": 0.9, "土": 1.1, "金": 1.5, "水": 1.0},
            "冬": {"木": 0.7, "火": 0.8, "土": 1.0, "金": 1.2, "水": 1.5}
        }
    
    def _init_time_influences(self) -> Dict[str, Dict[str, float]]:
        """初始化时辰影响"""
        return {
            "子时": {"水": 1.3, "木": 1.1, "火": 0.8, "土": 0.9, "金": 1.0},
            "丑时": {"土": 1.3, "金": 1.1, "水": 1.0, "木": 0.8, "火": 0.7},
            "寅时": {"木": 1.3, "火": 1.1, "土": 0.9, "金": 0.7, "水": 1.0},
            "卯时": {"木": 1.4, "火": 1.2, "土": 0.8, "金": 0.6, "水": 1.0},
            "辰时": {"土": 1.3, "木": 1.0, "火": 0.9, "金": 1.1, "水": 0.9},
            "巳时": {"火": 1.3, "土": 1.1, "金": 0.9, "水": 0.8, "木": 1.0},
            "午时": {"火": 1.4, "土": 1.2, "金": 0.8, "水": 0.6, "木": 1.0},
            "未时": {"土": 1.3, "火": 1.0, "金": 1.1, "水": 0.8, "木": 0.9},
            "申时": {"金": 1.3, "水": 1.1, "木": 0.8, "火": 0.7, "土": 1.0},
            "酉时": {"金": 1.4, "水": 1.2, "木": 0.6, "火": 0.8, "土": 1.0},
            "戌时": {"土": 1.3, "金": 1.0, "水": 0.9, "木": 0.8, "火": 1.1},
            "亥时": {"水": 1.3, "木": 1.1, "金": 1.0, "火": 0.7, "土": 0.9}
        }
    
    def divine_hexagram(self, method: str = "yarrow") -> Hexagram:
        """占卜卦象"""
        if method == "yarrow":
            return self._yarrow_divination()
        elif method == "coin":
            return self._coin_divination()
        else:
            return self._random_hexagram()
    
    def _yarrow_divination(self) -> Hexagram:
        """蓍草占卜法（简化版）"""
        yao_lines = []
        for i in range(6):
            # 简化的蓍草算法
            first_division = random.randint(1, 49)
            remainder = first_division % 4
            if remainder == 1:
                yao_type = "老阳"  # 变爻
                changing = True
            elif remainder == 2:
                yao_type = "少阴"
                changing = False
            elif remainder == 3:
                yao_type = "少阳"
                changing = False
            else:
                yao_type = "老阴"  # 变爻
                changing = True
            
            yao_lines.append(YaoLine(
                position=i+1,
                type="阳爻" if "阳" in yao_type else "阴爻",
                changing=changing
            ))
        
        # 根据爻线确定上下卦
        lower_trigram = self._determine_trigram(yao_lines[:3])
        upper_trigram = self._determine_trigram(yao_lines[3:])
        
        return Hexagram(lower_trigram, upper_trigram)
    
    def _coin_divination(self) -> Hexagram:
        """铜钱占卜法"""
        yao_lines = []
        for i in range(6):
            # 投掷三枚铜钱
            coins = [random.choice(["正", "反"]) for _ in range(3)]
            zheng_count = coins.count("正")
            
            if zheng_count == 3:
                yao_type = "老阳"
                changing = True
            elif zheng_count == 2:
                yao_type = "少阴"
                changing = False
            elif zheng_count == 1:
                yao_type = "少阳"
                changing = False
            else:
                yao_type = "老阴"
                changing = True
            
            yao_lines.append(YaoLine(
                position=i+1,
                type="阳爻" if "阳" in yao_type else "阴爻",
                changing=changing
            ))
        
        lower_trigram = self._determine_trigram(yao_lines[:3])
        upper_trigram = self._determine_trigram(yao_lines[3:])
        
        return Hexagram(lower_trigram, upper_trigram)
    
    def _random_hexagram(self) -> Hexagram:
        """随机生成卦象"""
        lower_trigram = random.choice(list(BaguaTrigram))
        upper_trigram = random.choice(list(BaguaTrigram))
        return Hexagram(lower_trigram, upper_trigram)
    
    def _determine_trigram(self, yao_lines: List[YaoLine]) -> BaguaTrigram:
        """根据三爻确定卦象"""
        pattern = [yao.type for yao in yao_lines]
        
        trigram_patterns = {
            ("阳爻", "阳爻", "阳爻"): BaguaTrigram.QIAN,
            ("阴爻", "阴爻", "阴爻"): BaguaTrigram.KUN,
            ("阳爻", "阴爻", "阴爻"): BaguaTrigram.ZHEN,
            ("阴爻", "阳爻", "阳爻"): BaguaTrigram.XUN,
            ("阴爻", "阳爻", "阴爻"): BaguaTrigram.KAN,
            ("阳爻", "阴爻", "阳爻"): BaguaTrigram.LI,
            ("阳爻", "阴爻", "阳爻"): BaguaTrigram.GEN,
            ("阴爻", "阳爻", "阳爻"): BaguaTrigram.DUI
        }
        
        return trigram_patterns.get(tuple(pattern), BaguaTrigram.QIAN)
    
    def calculate_wuxing_influence(self, element1: str, element2: str, 
                                 season: str = "春", time: str = "子时") -> float:
        """计算五行相互影响"""
        base_influence = 1.0
        
        # 相生关系
        if element2 in self.wuxing_relationships["相生"].get(element1, []):
            base_influence *= 1.3  # 相生加成
        
        # 相克关系
        elif element2 in self.wuxing_relationships["相克"].get(element1, []):
            base_influence *= 0.7  # 相克减成
        
        # 相侮关系
        elif element2 in self.wuxing_relationships["相侮"].get(element1, []):
            base_influence *= 0.8  # 相侮减成
        
        # 季节影响
        seasonal_modifier = self.seasonal_influences.get(season, {}).get(element1, 1.0)
        
        # 时辰影响
        time_modifier = self.time_influences.get(time, {}).get(element1, 1.0)
        
        return base_influence * seasonal_modifier * time_modifier
    
    def interpret_hexagram_for_action(self, hexagram: Hexagram, action_type: str) -> Dict[str, Any]:
        """为特定行动解释卦象"""
        interpretation = self.hexagram_interpretations.get(hexagram.name, {})
        
        # 根据行动类型调整解释
        action_guidance = {
            "attack": self._interpret_for_attack(hexagram, interpretation),
            "defend": self._interpret_for_defense(hexagram, interpretation),
            "move": self._interpret_for_movement(hexagram, interpretation),
            "meditate": self._interpret_for_meditation(hexagram, interpretation),
            "study": self._interpret_for_study(hexagram, interpretation)
        }
        
        return {
            "hexagram": hexagram.name,
            "basic_meaning": interpretation.get("含义", ""),
            "action_guidance": action_guidance.get(action_type, ""),
            "timing": interpretation.get("时机", ""),
            "success_probability": self._calculate_success_probability(hexagram, action_type),
            "recommended_strategy": self._recommend_strategy(hexagram, action_type)
        }
    
    def _interpret_for_attack(self, hexagram: Hexagram, interpretation: Dict) -> str:
        """攻击行动的卦象解释"""
        if hexagram.name == "乾为天":
            return "天行健，正是主动出击的好时机，攻势如雷霆万钧"
        elif hexagram.name == "坤为地":
            return "地势坤，不宜主动攻击，应以守为攻，后发制人"
        elif hexagram.name == "水雷屯":
            return "屯卦示警，攻击时机未到，需要更多准备"
        else:
            return "卦象显示需要谨慎考虑攻击时机"
    
    def _interpret_for_defense(self, hexagram: Hexagram, interpretation: Dict) -> str:
        """防御行动的卦象解释"""
        if hexagram.name == "坤为地":
            return "坤德厚载，防御如山，可保万全"
        elif hexagram.name == "乾为天":
            return "乾阳过盛，不宜纯守，应攻守兼备"
        else:
            return "卦象提示防御策略需要灵活调整"
    
    def _interpret_for_movement(self, hexagram: Hexagram, interpretation: Dict) -> str:
        """移动行动的卦象解释"""
        return f"根据{hexagram.name}卦象，移动时需要考虑方位和时机"
    
    def _interpret_for_meditation(self, hexagram: Hexagram, interpretation: Dict) -> str:
        """冥想行动的卦象解释"""
        return f"{hexagram.name}卦象有利于内省修炼，可获得智慧启发"
    
    def _interpret_for_study(self, hexagram: Hexagram, interpretation: Dict) -> str:
        """学习行动的卦象解释"""
        return f"{hexagram.name}卦象适合学习研究，可增进知识修为"
    
    def _calculate_success_probability(self, hexagram: Hexagram, action_type: str) -> float:
        """计算行动成功概率"""
        base_probability = 0.5
        
        # 根据卦象调整
        if hexagram.name == "乾为天" and action_type == "attack":
            base_probability += 0.2
        elif hexagram.name == "坤为地" and action_type == "defend":
            base_probability += 0.2
        elif hexagram.name == "水雷屯" and action_type in ["attack", "move"]:
            base_probability -= 0.1
        
        return max(0.1, min(0.9, base_probability))
    
    def _recommend_strategy(self, hexagram: Hexagram, action_type: str) -> str:
        """推荐策略"""
        strategies = {
            "乾为天": "刚健进取，主动出击",
            "坤为地": "柔顺承载，以静制动",
            "水雷屯": "积蓄力量，等待时机",
            "山水蒙": "虚心学习，求师问道"
        }
        
        return strategies.get(hexagram.name, "因时制宜，灵活应变")
    
    def analyze_bagua_position(self, position: str) -> Dict[str, Any]:
        """分析八卦位置的属性和影响"""
        # 将字符串位置转换为BaguaTrigram枚举
        position_map = {
            "乾": BaguaTrigram.QIAN,
            "坤": BaguaTrigram.KUN,
            "震": BaguaTrigram.ZHEN,
            "巽": BaguaTrigram.XUN,
            "坎": BaguaTrigram.KAN,
            "离": BaguaTrigram.LI,
            "艮": BaguaTrigram.GEN,
            "兑": BaguaTrigram.DUI
        }
        
        trigram = position_map.get(position)
        if not trigram:
            return {
                "position": position,
                "attributes": {},
                "influence": "未知位置",
                "element": "无",
                "direction": "无"
            }
        
        attributes = self.bagua_attributes.get(trigram, {})
        
        return {
            "position": position,
            "attributes": attributes,
            "influence": f"{attributes.get('象', '未知')}之象，{attributes.get('性', '未知')}之性",
            "element": attributes.get('五行', WuxingElement.TU).value,
            "direction": attributes.get('方位', '中央'),
            "season": attributes.get('季节', '四季'),
            "number": attributes.get('数', 0),
            "virtue": attributes.get('德', '未知')
        }

def get_current_time_influences() -> Tuple[str, str]:
    """获取当前时间的季节和时辰影响"""
    now = datetime.now()
    
    # 简化的季节判断
    month = now.month
    if month in [3, 4, 5]:
        season = "春"
    elif month in [6, 7, 8]:
        season = "夏"
    elif month in [9, 10, 11]:
        season = "秋"
    else:
        season = "冬"
    
    # 简化的时辰判断
    hour = now.hour
    time_map = {
        23: "子时", 0: "子时", 1: "丑时", 2: "丑时",
        3: "寅时", 4: "寅时", 5: "卯时", 6: "卯时",
        7: "辰时", 8: "辰时", 9: "巳时", 10: "巳时",
        11: "午时", 12: "午时", 13: "未时", 14: "未时",
        15: "申时", 16: "申时", 17: "酉时", 18: "酉时",
        19: "戌时", 20: "戌时", 21: "亥时", 22: "亥时"
    }
    
    time_period = time_map.get(hour, "子时")
    
    return season, time_period