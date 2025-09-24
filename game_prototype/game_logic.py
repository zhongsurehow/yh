import random
import math
import json
import time
import os
from typing import Dict, List, Optional, Tuple, Any
from data_models import GameState, Player, Card, StatusEffect, LogEntry
from event_bus import EventBus

# 导入正宗易学系统
from authentic_yixue_system import (
    AuthenticYixueSystem, WuxingElement, BaguaTrigram, 
    get_current_time_influences
)

# 全局卡牌数据缓存
_cards_cache = None

def get_card_by_id(card_id: str) -> Optional[Card]:
    """根据ID获取卡牌信息"""
    global _cards_cache
    
    if _cards_cache is None:
        try:
            with open('data/cards.json', 'r', encoding='utf-8') as f:
                cards_data = json.load(f)
                _cards_cache = {}
                for card_data in cards_data:
                    card = Card(**card_data)
                    _cards_cache[card.id] = card
        except FileNotFoundError:
            _cards_cache = {}
    
    return _cards_cache.get(card_id)

def apply_weather_effects_to_game(game_state: GameState):
    """应用天气效果到游戏状态"""
    if not hasattr(game_state, 'current_weather'):
        # 随机选择初始天气
        weather_types = ["晴朗", "雨天", "雾天"]
        game_state.current_weather = random.choice(weather_types)
    
    # 每5回合可能改变天气
    if game_state.turn % 5 == 0 and random.random() < 0.3:
        weather_effects = enhanced_mechanics.weather_effects
        new_weather = random.choice(weather_effects)
        game_state.current_weather = new_weather.name
        
        # 应用天气效果
        enhanced_mechanics.apply_weather_effects(game_state, new_weather)
        
        # 记录天气变化
        log_entry = LogEntry(
            timestamp=time.time(),
            player_id="system",
            action="weather_change",
            details={"new_weather": new_weather.name, "description": new_weather.description}
        )
        game_state.game_log.append(log_entry)
from enhanced_game_mechanics import EnhancedGameMechanics, StrategicDepth, CombatPhase, TerrainType

# 初始化易学系统
yixue_system = AuthenticYixueSystem()

# 初始化增强游戏机制系统
enhanced_mechanics = EnhancedGameMechanics()

class StrategicGameLogic:
    """增强的游戏逻辑系统，融合易学智慧与三十六计"""
    
    def __init__(self):
        self.wuxing_cycle = {
            "木": {"生": "火", "克": "土", "被克": "金"},
            "火": {"生": "土", "克": "金", "被克": "水"},
            "土": {"生": "金", "克": "水", "被克": "木"},
            "金": {"生": "水", "克": "木", "被克": "火"},
            "水": {"生": "木", "克": "火", "被克": "土"}
        }
        self.current_terrain = TerrainType.VOID
        self.current_weather = None
        self.combat_phase = CombatPhase.PREPARATION
        
        self.bagua_positions = {
            "乾": {"方位": "西北", "属性": "天", "元素": "金", "特效": "leadership"},
            "坤": {"方位": "西南", "属性": "地", "元素": "土", "特效": "stability"},
            "震": {"方位": "东", "属性": "雷", "元素": "木", "特效": "initiative"},
            "巽": {"方位": "东南", "属性": "风", "元素": "木", "特效": "flexibility"},
            "坎": {"方位": "北", "属性": "水", "元素": "水", "特效": "wisdom"},
            "离": {"方位": "南", "属性": "火", "元素": "火", "特效": "clarity"},
            "艮": {"方位": "东北", "属性": "山", "元素": "土", "特性": "patience"},
            "兑": {"方位": "西", "属性": "泽", "元素": "金", "特效": "communication"}
        }
        
        self.sanshiliu_ji = {
            "瞒天过海": {"类型": "胜战计", "效果": "隐藏行动", "消耗": 3},
            "围魏救赵": {"类型": "敌战计", "效果": "转移目标", "消耗": 4},
            "借刀杀人": {"类型": "攻战计", "效果": "利用他人", "消耗": 2},
            "以逸待劳": {"类型": "混战计", "效果": "保存实力", "消耗": 1},
            "趁火打劫": {"类型": "并战计", "效果": "趁机获利", "消耗": 2},
            "声东击西": {"类型": "败战计", "效果": "迷惑对手", "消耗": 3}
        }

def calculate_elemental_bonus(card_element: str, player_position: str, game_state: GameState) -> float:
    """计算五行相生相克加成（增强版）"""
    logic = StrategicGameLogic()
    
    if player_position not in logic.bagua_positions:
        return 1.0
    
    position_element = logic.bagua_positions[player_position]["元素"]
    
    # 获取当前时间影响
    season, time_period = get_current_time_influences()
    
    # 使用正宗易学系统计算五行影响
    yixue_influence = yixue_system.calculate_wuxing_influence(
        card_element, position_element, season, time_period
    )
    
    # 传统五行关系（保持兼容性）
    traditional_bonus = 1.0
    
    # 相生加成
    if logic.wuxing_cycle[position_element]["生"] == card_element:
        traditional_bonus = 1.3
    elif logic.wuxing_cycle[card_element]["生"] == position_element:
        traditional_bonus = 1.2
    # 相克减成
    elif logic.wuxing_cycle[position_element]["克"] == card_element:
        traditional_bonus = 0.7
    elif logic.wuxing_cycle[card_element]["克"] == position_element:
        traditional_bonus = 0.8
    
    # 结合传统计算和易学系统
    final_bonus = (traditional_bonus + yixue_influence) / 2
    
    return max(0.3, min(2.0, final_bonus))  # 限制在合理范围内

def divine_action_guidance(player_id: str, action_type: str, game_state: GameState) -> dict:
    """为玩家行动提供卦象指导"""
    try:
        # 占卜卦象
        hexagram = yixue_system.divine_hexagram("coin")
        
        # 获取行动指导
        guidance = yixue_system.interpret_hexagram_for_action(hexagram, action_type)
        
        # 记录占卜结果
        game_state.logs.append({
            "message": f"占得{guidance.get('hexagram', '未知')}卦：{guidance.get('action_guidance', '谨慎行事')}",
            "type": "divination"
        })
        
        return guidance
    except Exception as e:
        print(f"卦象指导错误: {e}")
        # 返回默认指导
        return {
            "hexagram": "未知",
            "action_guidance": "谨慎行事",
            "success_probability": 0.5
        }

def apply_yinyang_balance(game_state: GameState, player_id: str, action_type: str):
    """应用阴阳平衡机制（增强版）"""
    try:
        player = game_state.players[player_id]
        
        # 获取卦象指导
        guidance = divine_action_guidance(player_id, action_type, game_state)
        success_probability = guidance.get('success_probability', 0.5)
        
        # 根据行动类型和卦象调整阴阳值
        base_yang_change = 0
        base_yin_change = 0
        
        if action_type in ["attack", "play_card"]:
            base_yang_change = 10
            base_yin_change = -5
        elif action_type in ["defend", "meditate"]:
            base_yin_change = 10
            base_yang_change = -5
        
        # 根据卦象成功率调整变化幅度
        yang_change = int(base_yang_change * success_probability)
        yin_change = int(base_yin_change * success_probability)
        
        # 确保玩家有yin_energy和yang_energy属性
        if not hasattr(player, 'yin_energy') or player.yin_energy is None:
            player.yin_energy = 50
        if not hasattr(player, 'yang_energy') or player.yang_energy is None:
            player.yang_energy = 50
            
        player.yang_energy = min(100, max(0, player.yang_energy + yang_change))
        player.yin_energy = min(100, max(0, player.yin_energy + yin_change))
        
        # 阴阳平衡奖励
        balance_diff = abs(player.yang_energy - player.yin_energy)
        if balance_diff <= 10:
            qi_bonus = int(2 * success_probability)
            player.qi += qi_bonus
            game_state.logs.append({
                "message": f"{player.name}达到阴阳平衡，获得{qi_bonus}点气！",
                "type": "balance"
            })
        
        return guidance
    except Exception as e:
        print(f"阴阳平衡应用错误: {e}")
        # 返回默认指导
        return {
            "hexagram": "未知",
            "action_guidance": "谨慎行事",
            "success_probability": 0.5
        }

def apply_effects(game_state: GameState, player_id: str, card_effects: list[dict], card_element: str):
    """应用卡牌效果，增强版本"""
    player = game_state.players[player_id]
    
    for effect in card_effects:
        effect_type = effect.get("type")
        value = effect.get("value", effect.get("amount", 1))
        
        # 计算五行加成
        elemental_bonus = calculate_elemental_bonus(card_element, str(player.position), game_state)
        enhanced_value = int(value * elemental_bonus)
        
        if effect_type == "DAMAGE":
            target = effect.get("target", "opponent")
            apply_damage(game_state, player_id, target, enhanced_value)
            
        elif effect_type == "HEAL":
            player.health = min(100, player.health + enhanced_value)
            
        elif effect_type == "DRAW_CARDS":
            draw_cards(game_state, player_id, enhanced_value)
            
        elif effect_type == "GAIN_QI":
            player.qi = min(100, player.qi + enhanced_value)
            
        elif effect_type == "APPLY_STATUS":
            status_name = effect.get("status")
            duration = effect.get("duration", 1)
            apply_status_effect(player, status_name, enhanced_value, duration)
            
        elif effect_type == "MODIFY_ATTRIBUTE":
            attribute = effect.get("attribute")
            modify_player_attribute(player, attribute, enhanced_value)

def apply_damage(game_state: GameState, source_player_id: str, target: str, damage: int, card: Card = None) -> Dict[str, Any]:
    """应用伤害到目标（增强版）"""
    result = {
        "damage_dealt": 0,
        "targets_hit": [],
        "effects": []
    }
    
    source_player = game_state.players[source_player_id]
    
    if target == "opponent":
        # 找到最近的对手
        target_player = find_nearest_opponent(game_state, source_player_id)
        if target_player:
            # 使用增强战斗系统
            if card:
                combat_result = enhanced_mechanics.simulate_advanced_combat(
                    source_player, target_player, card, game_state
                )
                result.update(combat_result)
            else:
                # 传统伤害计算
                actual_damage = max(1, damage - target_player.defense)
                target_player.health = max(0, target_player.health - actual_damage)
                result["damage_dealt"] = actual_damage
            
            result["targets_hit"].append(target_player.id)
    
    elif target == "all_opponents":
        for player_id, player in game_state.players.items():
            if player_id != source_player_id:
                if card:
                    combat_result = enhanced_mechanics.simulate_advanced_combat(
                        source_player, player, card, game_state
                    )
                    result["damage_dealt"] += combat_result["damage_dealt"]
                    result["effects"].extend(combat_result["effects_applied"])
                else:
                    actual_damage = max(1, damage - player.defense)
                    player.health = max(0, player.health - actual_damage)
                    result["damage_dealt"] += actual_damage
                
                result["targets_hit"].append(player_id)
    
    return result

def find_nearest_opponent(game_state: GameState, player_id: str) -> Optional[Player]:
    """找到最近的对手"""
    current_player = game_state.players[player_id]
    min_distance = float('inf')
    nearest_opponent = None
    
    for pid, player in game_state.players.items():
        if pid != player_id:
            distance = calculate_position_distance(current_player.position, player.position)
            if distance < min_distance:
                min_distance = distance
                nearest_opponent = player
                
    return nearest_opponent

def calculate_position_distance(pos1, pos2) -> int:
    """计算八卦位置距离"""
    # 位置映射到数字
    position_map = {
        "center": 0, "north": 1, "northeast": 2, "east": 3,
        "southeast": 4, "south": 5, "southwest": 6, "west": 7, "northwest": 8
    }
    
    # 如果是字符串位置，转换为数字
    if isinstance(pos1, str):
        pos1 = position_map.get(pos1, 0)
    if isinstance(pos2, str):
        pos2 = position_map.get(pos2, 0)
    
    # 八卦环形排列，计算最短距离
    diff = abs(pos1 - pos2)
    return min(diff, 8 - diff)

def draw_cards(game_state: GameState, player_id: str, count: int):
    """抽牌"""
    player = game_state.players[player_id]
    for _ in range(count):
        if game_state.deck:
            card = game_state.deck.pop()
            player.hand.append(card)

def apply_status_effect(player: Player, status_name: str, value: int, duration: int):
    """应用状态效果"""
    status = StatusEffect(name=status_name, duration=duration, value=value)
    player.status_effects.append(status)

def modify_player_attribute(player: Player, attribute: str, value: int):
    """修改玩家属性"""
    if attribute == "defense":
        player.defense += value
    elif attribute == "qi":
        player.qi = max(0, min(100, player.qi + value))
    elif attribute == "dao":
        player.dao = max(0, min(100, player.dao + value))

def update_status_effects(player: Player):
    """更新状态效果"""
    active_effects = []
    for effect in player.status_effects:
        effect.duration -= 1
        if effect.duration > 0:
            active_effects.append(effect)
        else:
            # 效果结束时的清理
            if effect.name == "defense_up":
                player.defense = max(0, player.defense - effect.value)
    
    player.status_effects = active_effects

def calculate_strategic_advantage(game_state: GameState, player_id: str) -> Dict[str, float]:
    """计算策略优势"""
    try:
        player = game_state.players[player_id]
        advantages = {
            "position": 0.0,
            "resources": 0.0,
            "balance": 0.0,
            "cards": 0.0
        }
        
        # 位置优势
        logic = StrategicGameLogic()
        if str(player.position) in logic.bagua_positions:
            position_info = logic.bagua_positions[str(player.position)]
            advantages["position"] = 0.1  # 基础位置加成
        
        # 资源优势
        advantages["resources"] = (player.qi + player.dao) / 200.0
        
        # 阴阳平衡优势
        if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
            balance_score = 1.0 - abs(player.yin_energy - player.yang_energy) / 100.0
            advantages["balance"] = balance_score * 0.2
        else:
            advantages["balance"] = 0.1  # 默认平衡值
        
        # 手牌优势
        advantages["cards"] = min(len(player.hand) / 10.0, 0.3)
        
        return advantages
    except Exception as e:
        print(f"战略优势计算错误: {e}")
        return {
            "position": 0.0,
            "resources": 0.0,
            "balance": 0.0,
            "cards": 0.0
        }

def process_player_action(game_state: GameState, player_id: str, action_data: dict, all_cards: list[Card]) -> GameState:
    """处理玩家行动的增强版本"""
    action_type = action_data.get('action')
    player = game_state.players[player_id]

    if game_state.action_points <= 0 and action_type != 'end_turn':
        return game_state

    # 记录行动日志
    log_entry = LogEntry(
        turn=game_state.turn,
        player_id=player_id,
        action_type=action_type,
        details=action_data,
        message=f"{player.name} 执行了 {action_type}"
    )
    game_state.logs.append(log_entry.model_dump())

    # 初始化本回合已打出的卡牌记录
    if not hasattr(player, 'played_cards_this_turn'):
        player.played_cards_this_turn = []

    if action_type == 'play_card':
        card_id = action_data.get('card_id')
        target_position = action_data.get('position', player.position)
        
        card_to_play = next((card for card in player.hand if card.id == card_id), None)
        if card_to_play and player.qi >= card_to_play.cost:
            player.hand.remove(card_to_play)
            player.qi -= card_to_play.cost
            game_state.discard_pile.append(card_id)
            
            # 应用卡牌效果
            if card_to_play.effects:
                apply_effects(game_state, player.id, card_to_play.effects, card_to_play.element)
            
            # 应用阴阳平衡
            apply_yinyang_balance(game_state, player_id, "play_card")

    elif action_type == 'meditate':
        # 冥想恢复气和调整阴阳
        player.qi = min(100, player.qi + 5)
        player.yin_energy = min(100, player.yin_energy + 3)
        apply_yinyang_balance(game_state, player_id, "meditate")

    elif action_type == 'study':
        if player.qi >= 3 and game_state.deck:
            player.qi -= 3
            player.dao = min(100, player.dao + 2)
            draw_cards(game_state, player_id, 1)

    elif action_type == 'move':
        new_position = action_data.get('position')
        if player.qi >= 2 and new_position != player.position:
            player.qi -= 2
            player.position = new_position
            apply_yinyang_balance(game_state, player_id, "move")

    elif action_type == 'strategic_action':
        # 新增：策略行动（三十六计）
        strategy = action_data.get('strategy')
        execute_strategic_action(game_state, player_id, strategy)

    # 更新状态效果
    update_status_effects(player)

    # 行动点消耗
    if action_type != 'end_turn':
        game_state.action_points -= 1

    # 回合结束逻辑
    if game_state.action_points <= 0 or action_type == 'end_turn':
        end_turn(game_state, player_id)

    # 检查胜利条件
    check_victory_conditions(game_state)

    return game_state

def execute_strategic_action(game_state: GameState, player_id: str, strategy: str):
    """执行三十六计策略行动"""
    player = game_state.players[player_id]
    logic = StrategicGameLogic()
    
    if strategy not in logic.sanshiliu_ji:
        return
    
    strategy_info = logic.sanshiliu_ji[strategy]
    cost = strategy_info["消耗"]
    
    if player.dao < cost:
        return
    
    player.dao -= cost
    
    # 根据不同策略执行不同效果
    if strategy == "瞒天过海":
        # 隐藏下一个行动
        apply_status_effect(player, "hidden", 1, 1)
    elif strategy == "围魏救赵":
        # 强制对手改变目标
        for pid, other_player in game_state.players.items():
            if pid != player_id:
                apply_status_effect(other_player, "confused", 1, 1)
    elif strategy == "借刀杀人":
        # 让两个对手互相攻击
        opponents = [p for pid, p in game_state.players.items() if pid != player_id]
        if len(opponents) >= 2:
            opponents[0].health -= 2
            opponents[1].health -= 2

def end_turn(game_state: GameState, player_id: str) -> Dict[str, Any]:
    """结束当前玩家回合（增强版）"""
    player = game_state.players[player_id]
    
    # 重置本回合连击记录
    if hasattr(player, 'played_cards_this_turn'):
        player.played_cards_this_turn = []
    
    # 重置行动点
    player.action_points = 3
    
    # 切换到下一个玩家
    player_ids = list(game_state.players.keys())
    current_index = player_ids.index(player_id)
    next_index = (current_index + 1) % len(player_ids)
    game_state.current_player_id = player_ids[next_index]
    
    # 增加回合数
    if next_index == 0:  # 一轮结束
        game_state.turn += 1
        
        # 应用天气效果
        apply_weather_effects_to_game(game_state)
        
        # 生成动态事件
        dynamic_events = enhanced_mechanics.generate_dynamic_events(game_state)
        for event in dynamic_events:
            apply_dynamic_event(game_state, event)
    
    # 为下一个玩家恢复气值
    next_player = game_state.players[game_state.current_player_id]
    next_player.qi = min(100, next_player.qi + 5)
    
    # 应用位置奖励
    position_advantage = enhanced_mechanics.positional_system.get(next_player.position)
    if position_advantage:
        next_player.qi = min(100, next_player.qi + position_advantage.qi_bonus)
    
    return {
        "success": True,
        "message": f"{player.name} 结束回合",
        "next_player": game_state.current_player_id,
        "turn": game_state.turn,
        "weather": getattr(game_state, 'current_weather', '晴朗')
    }

def apply_dynamic_event(game_state: GameState, event: Dict[str, Any]):
    """应用动态事件"""
    import time
    
    event_type = event.get("type")
    
    if event_type == "qi_surge":
        # 所有玩家恢复气值
        for player in game_state.players.values():
            player.qi = min(100, player.qi + 5)
    
    elif event_type == "wisdom_enlightenment":
        # 所有玩家抽取卡牌（这里简化处理）
        for player in game_state.players.values():
            if len(player.hand) < 10:  # 手牌上限
                # 这里应该从牌库抽牌，暂时简化
                pass
    
    elif event_type == "balance_change":
        # 阴阳值变化
        for player in game_state.players.values():
            if hasattr(player, 'yin_energy') and hasattr(player, 'yang_energy'):
                change = random.randint(-10, 10)
                player.yin_energy = max(0, min(100, player.yin_energy + change))
                player.yang_energy = max(0, min(100, player.yang_energy - change))
    
    # 记录事件
    log_entry = LogEntry(
        timestamp=time.time(),
        player_id="system",
        action="dynamic_event",
        details=event
    )
    game_state.game_log.append(log_entry)

def check_victory_conditions(game_state: GameState):
    """检查胜利条件"""
    alive_players = [pid for pid, player in game_state.players.items() if player.health > 0]
    
    if len(alive_players) == 1:
        game_state.winner = alive_players[0]
        game_state.status = "finished"
    elif game_state.turn > 30:  # 防止无限游戏，降低回合限制
        # 按综合得分判定胜者
        best_player = max(
            game_state.players.items(),
            key=lambda x: x[1].health + x[1].qi + x[1].dao + x[1].wisdom
        )
        game_state.winner = best_player[0]
        game_state.status = "finished"

def execute_enhanced_combat(attacker: Player, defender: Player, card: Card, game_state: GameState) -> Dict[str, Any]:
    """执行增强战斗系统"""
    return enhanced_mechanics.simulate_advanced_combat(attacker, defender, card, game_state)

def calculate_combo_effects(played_cards: List[Card], player: Player) -> Tuple[int, List[str]]:
    """计算连击效果"""
    return enhanced_mechanics.calculate_combo_bonus(played_cards, player)

def apply_positional_strategy(game_state: GameState, player_id: str, target_position: str) -> bool:
    """应用位置策略"""
    player = game_state.players[player_id]
    
    # 检查移动是否合法
    if target_position not in enhanced_mechanics.positional_system:
        return False
    
    # 计算移动成本
    current_advantage = enhanced_mechanics.positional_system[player.position]
    target_advantage = enhanced_mechanics.positional_system[target_position]
    
    movement_cost = target_advantage.movement_cost
    if player.qi < movement_cost:
        return False
    
    # 执行移动
    player.qi -= movement_cost
    player.position = target_position
    
    return True

def change_terrain(game_state: GameState, new_terrain: TerrainType):
    """改变地形"""
    logic = StrategicGameLogic()
    logic.current_terrain = new_terrain
    
    # 应用地形效果到所有玩家
    terrain_effects = enhanced_mechanics.terrain_effects.get(new_terrain.value, {})
    
    for player in game_state.players.values():
        if "element_bonus" in terrain_effects:
            for element, bonus in terrain_effects["element_bonus"].items():
                if element == "all":
                    for elem in player.elements:
                        player.elements[elem] = int(player.elements[elem] * bonus)
                elif element in player.elements:
                    player.elements[element] = int(player.elements[element] * bonus)

def apply_weather_change(game_state: GameState, weather_name: str):
    """应用天气变化"""
    weather_effects = enhanced_mechanics.weather_effects
    selected_weather = None
    
    for weather in weather_effects:
        if weather.name == weather_name:
            selected_weather = weather
            break
    
    if selected_weather:
        enhanced_mechanics.apply_weather_effects(game_state, selected_weather)

def get_tactical_suggestions(player: Player, game_state: GameState) -> List[str]:
    """获取战术建议"""
    return enhanced_mechanics.generate_tactical_suggestions(player, game_state)

def calculate_strategic_depth(game_state: GameState) -> str:
    """计算当前策略深度"""
    depth = enhanced_mechanics.calculate_strategic_depth(game_state)
    return depth.value

def enhance_ai_decision(player: Player, available_actions: List[str], game_state: GameState) -> Dict[str, float]:
    """增强AI决策"""
    return enhanced_mechanics.enhance_ai_decision_making(player, available_actions, game_state)

def generate_dynamic_events(game_state: GameState) -> List[Dict[str, Any]]:
    """生成动态事件"""
    return enhanced_mechanics.generate_dynamic_events(game_state)

def execute_combo_action(game_state: GameState, player_id: str, card_indices: List[int]) -> Dict[str, Any]:
    """执行连击行动"""
    player = game_state.players[player_id]
    
    if len(card_indices) < 2:
        return {"success": False, "message": "连击至少需要2张卡牌"}
    
    # 获取选中的卡牌
    selected_cards = []
    for index in sorted(card_indices, reverse=True):
        if 0 <= index < len(player.hand):
            selected_cards.append(player.hand.pop(index))
    
    if len(selected_cards) < 2:
        return {"success": False, "message": "卡牌选择无效"}
    
    # 计算连击效果
    combo_bonus, special_effects = calculate_combo_effects(selected_cards, player)
    
    # 寻找目标
    target = find_nearest_opponent(game_state, player_id)
    if not target:
        return {"success": False, "message": "没有有效目标"}
    
    # 计算总伤害
    base_damage = sum(getattr(card, 'damage', 10) for card in selected_cards)
    total_damage = base_damage + combo_bonus
    
    # 应用伤害
    target.health = max(0, target.health - total_damage)
    
    # 应用特殊效果
    for effect in special_effects:
        apply_combo_special_effect(player, target, effect)
    
    return {
        "success": True,
        "damage": total_damage,
        "combo_bonus": combo_bonus,
        "special_effects": special_effects,
        "message": f"连击成功！造成{total_damage}点伤害"
    }

def apply_combo_special_effect(caster: Player, target: Player, effect: str):
    """应用连击特殊效果"""
    if effect == "restore_qi":
        caster.qi = min(100, caster.qi + 10)
    elif effect == "cleanse_debuffs":
        caster.status_effects = [e for e in caster.status_effects if e.type != "debuff"]
    elif effect == "chain_lightning":
        # 连锁闪电效果
        target.health = max(0, target.health - 5)
    elif effect == "speed_boost":
        apply_status_effect(caster, "速度提升", 2, 3)
    elif effect == "elemental_fusion":
        # 元素融合，增强下次攻击
        apply_status_effect(caster, "元素融合", 10, 2)
    elif effect == "penetrate_defense":
        # 穿透防御
        apply_status_effect(target, "防御穿透", -5, 2)
    elif effect == "terrain_control":
        # 地形控制
        apply_status_effect(caster, "地形掌控", 5, 3)
    elif effect == "resource_gain":
        # 资源获得
        caster.dao = min(100, caster.dao + 5)
    elif effect == "elemental_mastery":
        # 元素精通
        for element in caster.elements:
            caster.elements[element] = min(100, caster.elements[element] + 5)
    elif effect == "ultimate_power":
        # 终极力量
        apply_status_effect(caster, "终极力量", 20, 1)
