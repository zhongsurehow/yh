#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
64卦完整数据生成器
作为易学大师，生成正宗的64卦牌数据
"""

import json
import os

class HexagramGenerator:
    """64卦生成器"""
    
    def __init__(self):
        # 八卦基础数据
        self.trigrams = {
            "qian": {"symbol": "☰", "element": "yang", "nature": "天", "attribute": "健"},
            "kun": {"symbol": "☷", "element": "yin", "nature": "地", "attribute": "顺"},
            "zhen": {"symbol": "☳", "element": "yang", "nature": "雷", "attribute": "动"},
            "xun": {"symbol": "☴", "element": "yin", "nature": "风", "attribute": "入"},
            "kan": {"symbol": "☵", "element": "yin", "nature": "水", "attribute": "陷"},
            "li": {"symbol": "☲", "element": "yang", "nature": "火", "attribute": "丽"},
            "gen": {"symbol": "☶", "element": "yang", "nature": "山", "attribute": "止"},
            "dui": {"symbol": "☱", "element": "yin", "nature": "泽", "attribute": "悦"}
        }
        
        # 64卦完整数据
        self.hexagrams_data = [
            (1, "乾", "qian", "qian", "乾为天", "元亨利贞", "天行健，君子以自强不息", "大哉乾元，万物资始", "legendary"),
            (2, "坤", "kun", "kun", "坤为地", "元亨，利牝马之贞", "地势坤，君子以厚德载物", "至哉坤元，万物资生", "legendary"),
            (3, "屯", "kan", "zhen", "水雷屯", "元亨利贞，勿用有攸往", "云雷屯，君子以经纶", "万物始生，艰难困顿", "rare"),
            (4, "蒙", "gen", "kan", "山水蒙", "亨，匪我求童蒙，童蒙求我", "山下出泉，蒙，君子以果行育德", "启蒙教育，去除愚昧", "common"),
            (5, "需", "kan", "qian", "水天需", "有孚，光亨，贞吉", "云上于天，需，君子以饮食宴乐", "等待时机，不可妄动", "uncommon"),
            (6, "讼", "qian", "kan", "天水讼", "有孚，窒惕，中吉", "天与水违行，讼，君子以作事谋始", "争讼之象，慎重行事", "uncommon"),
            (7, "师", "kun", "kan", "地水师", "贞，丈人吉，无咎", "地中有水，师，君子以容民畜众", "用兵之道，以正治国", "rare"),
            (8, "比", "kan", "kun", "水地比", "吉，原筮元永贞", "地上有水，比，先王以建万国", "亲比和睦，团结合作", "common"),
            (9, "小畜", "xun", "qian", "风天小畜", "亨，密云不雨", "风行天上，小畜，君子以懿文德", "小有积蓄，尚未丰盈", "common"),
            (10, "履", "qian", "dui", "天泽履", "履虎尾，不咥人，亨", "上天下泽，履，君子以辨上下", "如履薄冰，谨慎前行", "uncommon"),
            (11, "泰", "kun", "qian", "地天泰", "小往大来，吉亨", "天地交，泰，后以财成天地之道", "天地交泰，万物通达", "rare"),
            (12, "否", "qian", "kun", "天地否", "否之匪人，不利君子贞", "天地不交，否，君子以俭德辟难", "天地不交，闭塞不通", "uncommon"),
            (13, "同人", "qian", "li", "天火同人", "同人于野，亨", "天与火，同人，君子以类族辨物", "志同道合，团结一心", "rare"),
            (14, "大有", "li", "qian", "火天大有", "元亨", "火在天上，大有，君子以遏恶扬善", "大有收获，功德圆满", "legendary"),
            (15, "谦", "kun", "gen", "地山谦", "亨，君子有终", "地中有山，谦，君子以裒多益寡", "谦逊美德，获得尊敬", "rare"),
            (16, "豫", "zhen", "kun", "雷地豫", "利建侯行师", "雷出地奋，豫，先王以作乐崇德", "和悦快乐，顺应天时", "common"),
            (17, "随", "dui", "zhen", "泽雷随", "元亨利贞，无咎", "泽中有雷，随，君子以向晦入宴息", "随顺时势，顺应变化", "common"),
            (18, "蛊", "gen", "xun", "山风蛊", "元亨，利涉大川", "山下有风，蛊，君子以振民育德", "整治腐败，革新图强", "uncommon"),
            (19, "临", "kun", "dui", "地泽临", "元亨利贞，至于八月有凶", "泽上有地，临，君子以教思无穷", "君临天下，教化万民", "rare"),
            (20, "观", "xun", "kun", "风地观", "盥而不荐，有孚颙若", "风行地上，观，先王以省方观民", "观察形势，深思熟虑", "uncommon"),
            (21, "噬嗑", "li", "zhen", "火雷噬嗑", "亨，利用狱", "雷电，噬嗑，先王以明罚敕法", "咬合断决，执法严明", "uncommon"),
            (22, "贲", "gen", "li", "山火贲", "亨，小利有攸往", "山下有火，贲，君子以明庶政", "文饰美化，外表华丽", "common"),
            (23, "剥", "gen", "kun", "山地剥", "不利有攸往", "山附于地，剥，上以厚下安宅", "剥落衰败，时运不济", "uncommon"),
            (24, "复", "kun", "zhen", "地雷复", "亨，出入无疾", "雷在地中，复，先王以至日闭关", "一阳来复，重新开始", "rare"),
            (25, "无妄", "qian", "zhen", "天雷无妄", "元亨利贞", "天下雷行，无妄，先王以茂对时", "顺应自然，不可妄为", "rare"),
            (26, "大畜", "gen", "qian", "山天大畜", "利贞，不家食吉", "天在山中，大畜，君子以多识前言往行", "大有积蓄，厚德载物", "legendary"),
            (27, "颐", "gen", "zhen", "山雷颐", "贞吉，观颐", "山下有雷，颐，君子以慎言语", "颐养身心，谨慎言行", "common"),
            (28, "大过", "dui", "xun", "泽风大过", "栋桡，利有攸往", "泽灭木，大过，君子以独立不惧", "大有过度，承担重任", "uncommon"),
            (29, "坎", "kan", "kan", "坎为水", "习坎，有孚，维心亨", "水洊至，习坎，君子以常德行", "重重险阻，需要智慧", "rare"),
            (30, "离", "li", "li", "离为火", "利贞，亨", "明两作，离，大人以继明照于四方", "光明磊落，文明昌盛", "rare"),
            (31, "咸", "dui", "gen", "泽山咸", "亨，利贞，取女吉", "山上有泽，咸，君子以虚受人", "感应相通，心心相印", "common"),
            (32, "恒", "zhen", "xun", "雷风恒", "亨，无咎，利贞", "雷风，恒，君子以立不易方", "持之以恒，坚持不懈", "uncommon"),
            (33, "遁", "qian", "gen", "天山遁", "亨，小利贞", "天下有山，遁，君子以远小人", "退避隐遁，远离小人", "uncommon"),
            (34, "大壮", "zhen", "qian", "雷天大壮", "利贞", "雷在天上，大壮，君子以非礼弗履", "阳气壮盛，刚健有力", "rare"),
            (35, "晋", "li", "kun", "火地晋", "康侯用锡马蕃庶", "明出地上，晋，君子以自昭明德", "光明上进，前程似锦", "rare"),
            (36, "明夷", "kun", "li", "地火明夷", "利艰贞", "明入地中，明夷，君子以莅众", "光明受损，韬光养晦", "uncommon"),
            (37, "家人", "xun", "li", "风火家人", "利女贞", "风自火出，家人，君子以言有物", "家庭和睦，各司其职", "common"),
            (38, "睽", "li", "dui", "火泽睽", "小事吉", "上火下泽，睽，君子以同而异", "意见分歧，求同存异", "uncommon"),
            (39, "蹇", "kan", "gen", "水山蹇", "利西南，不利东北", "山上有水，蹇，君子以反身修德", "艰难险阻，反省修身", "uncommon"),
            (40, "解", "zhen", "kan", "雷水解", "利西南，无所往", "雷雨作，解，君子以赦过宥罪", "解除困难，宽恕过错", "common"),
            (41, "损", "gen", "dui", "山泽损", "有孚，元吉，无咎", "山下有泽，损，君子以惩忿窒欲", "减损克制，修身养性", "uncommon"),
            (42, "益", "xun", "zhen", "风雷益", "利有攸往，利涉大川", "风雷，益，君子以见善则迁", "增益进步，见贤思齐", "rare"),
            (43, "夬", "dui", "qian", "泽天夬", "扬于王庭，孚号", "泽上于天，夬，君子以施禄及下", "决断果敢，除恶务尽", "rare"),
            (44, "姤", "qian", "xun", "天风姤", "女壮，勿用取女", "天下有风，姤，后以施命诰四方", "不期而遇，意外相逢", "uncommon"),
            (45, "萃", "dui", "kun", "泽地萃", "亨，王假有庙", "泽上于地，萃，君子以除戎器", "聚集汇合，团结一致", "common"),
            (46, "升", "kun", "xun", "地风升", "元亨，用见大人", "地中生木，升，君子以顺德", "上升发展，步步高升", "rare"),
            (47, "困", "dui", "kan", "泽水困", "亨，贞，大人吉", "泽无水，困，君子以致命遂志", "困顿艰难，坚持理想", "uncommon"),
            (48, "井", "kan", "xun", "水风井", "改邑不改井", "木上有水，井，君子以劳民劝相", "井水不竭，泽被万民", "common"),
            (49, "革", "dui", "li", "泽火革", "巳日乃孚", "泽中有火，革，君子以治历明时", "变革更新，除旧布新", "rare"),
            (50, "鼎", "li", "xun", "火风鼎", "元吉，亨", "木上有火，鼎，君子以正位凝命", "鼎新革故，稳固根基", "legendary"),
            (51, "震", "zhen", "zhen", "震为雷", "亨，震来虩虩", "洊雷，震，君子以恐惧修省", "震动警醒，反省修身", "rare"),
            (52, "艮", "gen", "gen", "艮为山", "艮其背，不获其身", "兼山，艮，君子以思不出其位", "止于至善，安分守己", "rare"),
            (53, "渐", "xun", "gen", "风山渐", "女归吉，利贞", "山上有木，渐，君子以居贤德", "循序渐进，稳步发展", "common"),
            (54, "归妹", "zhen", "dui", "雷泽归妹", "征凶，无攸利", "泽上有雷，归妹，君子以永终知敝", "归顺从属，知进退", "uncommon"),
            (55, "丰", "zhen", "li", "雷火丰", "亨，王假之", "雷电皆至，丰，君子以折狱致刑", "丰盛繁荣，光明正大", "legendary"),
            (56, "旅", "li", "gen", "火山旅", "小亨，旅贞吉", "山上有火，旅，君子以明慎用刑", "旅途奔波，谨慎行事", "common"),
            (57, "巽", "xun", "xun", "巽为风", "小亨，利有攸往", "随风，巽，君子以申命行事", "顺风而行，柔顺谦逊", "common"),
            (58, "兑", "dui", "dui", "兑为泽", "亨，利贞", "丽泽，兑，君子以朋友讲习", "和悦喜乐，朋友相聚", "common"),
            (59, "涣", "xun", "kan", "风水涣", "亨，王假有庙", "风行水上，涣，先王以享于帝", "涣散离析，需要团结", "uncommon"),
            (60, "节", "kan", "dui", "水泽节", "亨，苦节不可贞", "泽上有水，节，君子以制数度", "节制有度，适可而止", "common"),
            (61, "中孚", "xun", "dui", "风泽中孚", "豚鱼吉，利涉大川", "泽上有风，中孚，君子以议狱缓死", "诚信中正，感化他人", "rare"),
            (62, "小过", "zhen", "gen", "雷山小过", "亨，利贞", "山上有雷，小过，君子以行过乎恭", "小有过度，谦恭有礼", "common"),
            (63, "既济", "kan", "li", "水火既济", "亨，小利贞", "水在火上，既济，君子以思患而豫防之", "功德圆满，防患未然", "legendary"),
            (64, "未济", "li", "kan", "火水未济", "亨，小狐汔济", "火在水上，未济，君子以慎辨物居方", "尚未完成，继续努力", "rare")
        ]
    
    def generate_hexagram_effects(self, number, name, upper_trigram, lower_trigram, rarity):
        """根据卦象特性生成游戏效果"""
        effects = []
        
        # 根据上下卦组合生成基础效果
        upper_attr = self.trigrams[upper_trigram]
        lower_attr = self.trigrams[lower_trigram]
        
        # 基础能量效果
        if upper_attr["element"] == "yang":
            effects.append({
                "type": "GAIN_YANG",
                "amount": 2 if rarity in ["legendary", "rare"] else 1,
                "description": f"获得{2 if rarity in ['legendary', 'rare'] else 1}点阳气"
            })
        else:
            effects.append({
                "type": "GAIN_YIN", 
                "amount": 2 if rarity in ["legendary", "rare"] else 1,
                "description": f"获得{2 if rarity in ['legendary', 'rare'] else 1}点阴气"
            })
        
        # 特殊效果基于卦象含义
        special_effects = {
            1: [{"type": "DRAW_CARDS", "amount": 2, "description": "天道酬勤，抽取2张卡牌"}],
            2: [{"type": "HEAL", "amount": 4, "description": "大地滋养，恢复4点生命值"}],
            3: [{"type": "ACCUMULATE_RESOURCES", "amount": 2, "description": "积蓄力量，获得2点资源"}],
            4: [{"type": "GAIN_WISDOM", "amount": 2, "description": "启蒙智慧，增加2点智慧"}],
            5: [{"type": "WAIT_BONUS", "multiplier": 1.5, "description": "等待时机，下次行动效果增强50%"}],
            # 可以继续为每个卦添加特殊效果
        }
        
        if number in special_effects:
            effects.extend(special_effects[number])
        
        return effects
    
    def generate_cost(self, rarity, number):
        """根据稀有度和卦序生成消耗"""
        base_costs = {
            "common": 2,
            "uncommon": 3,
            "rare": 4,
            "legendary": 5
        }
        
        # 特殊卦象调整
        if number in [1, 2]:  # 乾坤二卦
            return 6
        elif number in [50, 55, 63]:  # 鼎、丰、既济
            return 5
        
        return base_costs.get(rarity, 3)
    
    def generate_conditions(self, upper_trigram, lower_trigram, rarity):
        """生成使用条件"""
        conditions = []
        
        if rarity in ["legendary", "rare"]:
            upper_attr = self.trigrams[upper_trigram]
            if upper_attr["element"] == "yang":
                conditions.append({
                    "type": "MIN_YANG",
                    "value": 2 if rarity == "rare" else 3,
                    "description": f"需要至少{2 if rarity == 'rare' else 3}点阳气"
                })
            else:
                conditions.append({
                    "type": "MIN_YIN",
                    "value": 2 if rarity == "rare" else 3,
                    "description": f"需要至少{2 if rarity == 'rare' else 3}点阴气"
                })
        
        return conditions
    
    def generate_complete_64_hexagrams(self):
        """生成完整的64卦数据"""
        hexagram_cards = {}
        
        for data in self.hexagrams_data:
            number, short_name, upper_trigram, lower_trigram, full_name, judgment, image, flavor, rarity = data
            
            card_id = f"hexagram_{number:02d}"
            
            # 生成卦象符号
            upper_symbol = self.trigrams[upper_trigram]["symbol"]
            lower_symbol = self.trigrams[lower_trigram]["symbol"]
            artwork = f"{upper_symbol}{lower_symbol}"
            
            # 确定主要元素
            upper_element = self.trigrams[upper_trigram]["element"]
            lower_element = self.trigrams[lower_trigram]["element"]
            main_element = upper_element  # 以上卦为主
            
            hexagram_card = {
                "id": card_id,
                "name": full_name,
                "short_name": short_name,
                "number": number,
                "description": image,
                "cost": self.generate_cost(rarity, number),
                "type": "hexagram",
                "rarity": rarity,
                "element": main_element,
                "upper_trigram": upper_trigram,
                "lower_trigram": lower_trigram,
                "judgment": judgment,
                "image": image,
                "effects": self.generate_hexagram_effects(number, short_name, upper_trigram, lower_trigram, rarity),
                "conditions": self.generate_conditions(upper_trigram, lower_trigram, rarity),
                "flavor_text": flavor,
                "artwork": artwork,
                "sound_effect": self.trigrams[upper_trigram]["nature"].lower(),
                "trigram_combination": f"{upper_trigram}_{lower_trigram}",
                "wuxing_element": self.get_wuxing_element(upper_trigram, lower_trigram),
                "season_bonus": self.get_season_bonus(upper_trigram, lower_trigram)
            }
            
            hexagram_cards[card_id] = hexagram_card
        
        return {
            "hexagram_cards": hexagram_cards,
            "card_sets": {
                "complete_64_hexagrams": {
                    "name": "完整六十四卦",
                    "description": "包含所有64卦的完整卡牌集合",
                    "cards": list(hexagram_cards.keys())
                },
                "basic_8_trigrams": {
                    "name": "基础八卦",
                    "description": "八个纯卦",
                    "cards": ["hexagram_01", "hexagram_02", "hexagram_29", "hexagram_30", "hexagram_51", "hexagram_52", "hexagram_57", "hexagram_58"]
                },
                "legendary_hexagrams": {
                    "name": "传奇卦象",
                    "description": "最强大的卦象",
                    "cards": [card_id for card_id, card in hexagram_cards.items() if card["rarity"] == "legendary"]
                }
            },
            "metadata": {
                "total_cards": len(hexagram_cards),
                "generation_date": "2024-09-24",
                "version": "1.0",
                "description": "完整的64卦牌数据，基于正宗易经文化"
            }
        }
    
    def get_wuxing_element(self, upper_trigram, lower_trigram):
        """获取五行属性"""
        wuxing_map = {
            "qian": "金", "dui": "金",
            "li": "火",
            "zhen": "木", "xun": "木", 
            "kan": "水",
            "gen": "土", "kun": "土"
        }
        return wuxing_map.get(upper_trigram, "土")
    
    def get_season_bonus(self, upper_trigram, lower_trigram):
        """获取季节加成"""
        season_map = {
            "qian": "秋", "dui": "秋",
            "li": "夏",
            "zhen": "春", "xun": "春",
            "kan": "冬",
            "gen": "冬", "kun": "夏"
        }
        return season_map.get(upper_trigram, "无")

def main():
    """主函数"""
    generator = HexagramGenerator()
    complete_data = generator.generate_complete_64_hexagrams()
    
    # 保存到文件
    output_file = "data/complete_64_hexagrams_full.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(complete_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 成功生成64卦数据，保存到: {output_file}")
    print(f"📊 总计生成 {complete_data['metadata']['total_cards']} 张卦牌")
    print(f"🎯 包含稀有度分布:")
    
    rarity_count = {}
    for card in complete_data["hexagram_cards"].values():
        rarity = card["rarity"]
        rarity_count[rarity] = rarity_count.get(rarity, 0) + 1
    
    for rarity, count in rarity_count.items():
        print(f"   {rarity}: {count}张")

if __name__ == "__main__":
    main()