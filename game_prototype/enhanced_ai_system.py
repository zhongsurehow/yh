"""
天机变游戏 - 增强AI系统
融合易学智慧、三十六计策略和现代AI算法
"""

import random
import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
from data_models import GameState, Player, Card
from game_logic import calculate_strategic_advantage, StrategicGameLogic

class AIPersonality(Enum):
    """AI性格类型"""
    SAGE = "sage"           # 贤者 - 平衡型，重视长远
    WARRIOR = "warrior"     # 武者 - 攻击型，积极进取
    SCHOLAR = "scholar"     # 学者 - 防御型，重视积累
    STRATEGIST = "strategist" # 谋士 - 计谋型，善用策略

class AIDecisionWeight(Enum):
    """AI决策权重"""
    SURVIVAL = "survival"       # 生存优先
    AGGRESSION = "aggression"   # 攻击优先
    RESOURCE = "resource"       # 资源优先
    BALANCE = "balance"         # 平衡优先
    STRATEGY = "strategy"       # 策略优先

@dataclass
class AIThought:
    """AI思考过程"""
    situation: str
    options: List[Dict[str, Any]]
    reasoning: str
    chosen_action: Dict[str, Any]
    confidence: float

class EnhancedAIPlayer:
    """增强AI玩家"""
    
    def __init__(self, player_id: str, personality: AIPersonality = AIPersonality.SAGE):
        self.player_id = player_id
        self.personality = personality
        self.memory = []  # 记忆系统
        self.strategy_history = []  # 策略历史
        self.opponent_models = {}  # 对手模型
        self.current_strategy = None
        self.confidence_level = 0.5
        
        # 根据性格设置权重
        self.decision_weights = self._init_personality_weights()
        
    def _init_personality_weights(self) -> Dict[AIDecisionWeight, float]:
        """根据性格初始化决策权重"""
        if self.personality == AIPersonality.SAGE:
            return {
                AIDecisionWeight.SURVIVAL: 0.3,
                AIDecisionWeight.AGGRESSION: 0.2,
                AIDecisionWeight.RESOURCE: 0.2,
                AIDecisionWeight.BALANCE: 0.2,
                AIDecisionWeight.STRATEGY: 0.1
            }
        elif self.personality == AIPersonality.WARRIOR:
            return {
                AIDecisionWeight.SURVIVAL: 0.2,
                AIDecisionWeight.AGGRESSION: 0.4,
                AIDecisionWeight.RESOURCE: 0.1,
                AIDecisionWeight.BALANCE: 0.1,
                AIDecisionWeight.STRATEGY: 0.2
            }
        elif self.personality == AIPersonality.SCHOLAR:
            return {
                AIDecisionWeight.SURVIVAL: 0.3,
                AIDecisionWeight.AGGRESSION: 0.1,
                AIDecisionWeight.RESOURCE: 0.4,
                AIDecisionWeight.BALANCE: 0.1,
                AIDecisionWeight.STRATEGY: 0.1
            }
        else:  # STRATEGIST
            return {
                AIDecisionWeight.SURVIVAL: 0.2,
                AIDecisionWeight.AGGRESSION: 0.2,
                AIDecisionWeight.RESOURCE: 0.1,
                AIDecisionWeight.BALANCE: 0.1,
                AIDecisionWeight.STRATEGY: 0.4
            }

    def analyze_game_state(self, game_state: GameState) -> Dict[str, Any]:
        """分析游戏状态"""
        player = game_state.players[self.player_id]
        opponents = [p for pid, p in game_state.players.items() if pid != self.player_id]
        
        analysis = {
            "self_status": self._analyze_self_status(player),
            "opponents_status": [self._analyze_opponent(opp) for opp in opponents],
            "board_state": self._analyze_board_state(game_state),
            "strategic_situation": self._analyze_strategic_situation(game_state),
            "yijing_guidance": self._get_yijing_guidance(game_state)
        }
        
        return analysis

    def _analyze_self_status(self, player: Player) -> Dict[str, Any]:
        """分析自身状态"""
        health_ratio = player.health / 100.0
        qi_ratio = player.qi / 100.0
        dao_ratio = player.dao / 100.0
        
        # 阴阳平衡分析
        yin_yang_balance = 1.0 - abs(player.yin - player.yang) / 100.0
        
        status = "excellent"
        if health_ratio < 0.3:
            status = "critical"
        elif health_ratio < 0.6:
            status = "warning"
        elif health_ratio < 0.8:
            status = "good"
            
        return {
            "health_ratio": health_ratio,
            "qi_ratio": qi_ratio,
            "dao_ratio": dao_ratio,
            "yin_yang_balance": yin_yang_balance,
            "hand_size": len(player.hand),
            "status": status,
            "position": player.position
        }

    def _analyze_opponent(self, opponent: Player) -> Dict[str, Any]:
        """分析对手状态"""
        return {
            "id": opponent.id,
            "health_ratio": opponent.health / 100.0,
            "estimated_threat": self._estimate_threat_level(opponent),
            "position": opponent.position,
            "hand_size": len(opponent.hand)
        }

    def _estimate_threat_level(self, opponent: Player) -> float:
        """估算对手威胁等级"""
        health_factor = opponent.health / 100.0
        resource_factor = (opponent.qi + opponent.dao) / 200.0
        hand_factor = min(len(opponent.hand) / 10.0, 1.0)
        
        return (health_factor * 0.4 + resource_factor * 0.4 + hand_factor * 0.2)

    def _analyze_board_state(self, game_state: GameState) -> Dict[str, Any]:
        """分析棋盘状态"""
        return {
            "turn": game_state.turn,
            "phase": game_state.phase,
            "season": game_state.season,
            "wuxing": game_state.wuxing,
            "deck_size": len(game_state.deck),
            "discard_size": len(game_state.discard_pile)
        }

    def _analyze_strategic_situation(self, game_state: GameState) -> Dict[str, Any]:
        """分析战略形势"""
        player = game_state.players[self.player_id]
        advantages = calculate_strategic_advantage(game_state, self.player_id)
        
        # 计算相对优势
        total_advantage = sum(advantages.values())
        
        situation = "balanced"
        if total_advantage > 0.6:
            situation = "advantageous"
        elif total_advantage < 0.3:
            situation = "disadvantageous"
            
        return {
            "advantages": advantages,
            "total_advantage": total_advantage,
            "situation": situation,
            "recommended_strategy": self._recommend_strategy(situation, advantages)
        }

    def _recommend_strategy(self, situation: str, advantages: Dict[str, float]) -> str:
        """推荐策略"""
        logic = StrategicGameLogic()
        
        if situation == "advantageous":
            # 优势时采用进攻策略
            return random.choice(["瞒天过海", "趁火打劫", "借刀杀人"])
        elif situation == "disadvantageous":
            # 劣势时采用防守策略
            return random.choice(["以逸待劳", "声东击西", "围魏救赵"])
        else:
            # 平衡时采用灵活策略
            return random.choice(list(logic.sanshiliu_ji.keys()))

    def _get_yijing_guidance(self, game_state: GameState) -> Dict[str, Any]:
        """获取易经指导"""
        player = game_state.players[self.player_id]
        
        # 根据当前状态选择相应的卦象指导
        if player.health < 30:
            guidance = {
                "hexagram": "坤为地",
                "advice": "厚德载物，以守为攻",
                "action": "defensive"
            }
        elif player.qi > 80:
            guidance = {
                "hexagram": "乾为天",
                "advice": "天行健，自强不息",
                "action": "aggressive"
            }
        else:
            guidance = {
                "hexagram": "太极",
                "advice": "阴阳调和，中庸之道",
                "action": "balanced"
            }
            
        return guidance

    def make_decision(self, game_state: GameState) -> AIThought:
        """做出决策"""
        analysis = self.analyze_game_state(game_state)
        player = game_state.players[self.player_id]
        
        # 生成可能的行动选项
        options = self._generate_action_options(game_state, player)
        
        # 评估每个选项
        evaluated_options = []
        for option in options:
            score = self._evaluate_action(option, analysis, game_state)
            evaluated_options.append({
                "action": option,
                "score": score,
                "reasoning": self._explain_reasoning(option, score, analysis)
            })
        
        # 选择最佳行动
        best_option = max(evaluated_options, key=lambda x: x["score"])
        
        # 添加随机性（根据性格调整）
        if self.personality == AIPersonality.STRATEGIST:
            # 策略家更理性，随机性较低
            randomness = 0.1
        else:
            randomness = 0.2
            
        if random.random() < randomness:
            # 偶尔选择次优选项增加不可预测性
            best_option = random.choice(evaluated_options[:3])
        
        thought = AIThought(
            situation=analysis["strategic_situation"]["situation"],
            options=evaluated_options,
            reasoning=best_option["reasoning"],
            chosen_action=best_option["action"],
            confidence=best_option["score"]
        )
        
        # 更新记忆
        self._update_memory(thought, game_state)
        
        return thought

    def _generate_action_options(self, game_state: GameState, player: Player) -> List[Dict[str, Any]]:
        """生成行动选项"""
        options = []
        
        # 出牌选项
        for card in player.hand:
            if player.qi >= card.cost:
                options.append({
                    "action": "play_card",
                    "card_id": card.id,
                    "card": card
                })
        
        # 冥想选项
        options.append({"action": "meditate"})
        
        # 学习选项
        if player.qi >= 3 and game_state.deck:
            options.append({"action": "study"})
        
        # 移动选项
        logic = StrategicGameLogic()
        for position_name in logic.bagua_positions.keys():
            if position_name != str(player.position) and player.qi >= 2:
                options.append({
                    "action": "move",
                    "position": position_name
                })
        
        # 策略行动选项
        for strategy in logic.sanshiliu_ji.keys():
            if player.dao >= logic.sanshiliu_ji[strategy]["消耗"]:
                options.append({
                    "action": "strategic_action",
                    "strategy": strategy
                })
        
        return options

    def _evaluate_action(self, action: Dict[str, Any], analysis: Dict[str, Any], game_state: GameState) -> float:
        """评估行动价值"""
        base_score = 0.5
        action_type = action["action"]
        
        # 根据性格和权重调整评分
        if action_type == "play_card":
            card = action["card"]
            base_score += self._evaluate_card_play(card, analysis)
            
        elif action_type == "meditate":
            # 冥想在资源不足时价值更高
            qi_ratio = analysis["self_status"]["qi_ratio"]
            base_score += (1.0 - qi_ratio) * 0.3
            base_score += self.decision_weights[AIDecisionWeight.BALANCE] * 0.2
            
        elif action_type == "study":
            # 学习在手牌不足时价值更高
            hand_size = analysis["self_status"]["hand_size"]
            base_score += (1.0 - min(hand_size / 7.0, 1.0)) * 0.4
            base_score += self.decision_weights[AIDecisionWeight.RESOURCE] * 0.3
            
        elif action_type == "move":
            base_score += self._evaluate_position_move(action, analysis)
            
        elif action_type == "strategic_action":
            base_score += self._evaluate_strategic_action(action, analysis)
        
        # 应用易经指导
        yijing_guidance = analysis["yijing_guidance"]
        if yijing_guidance["action"] == "aggressive" and action_type in ["play_card", "strategic_action"]:
            base_score += 0.1
        elif yijing_guidance["action"] == "defensive" and action_type in ["meditate", "study"]:
            base_score += 0.1
        
        return max(0.0, min(1.0, base_score))

    def _evaluate_card_play(self, card: Card, analysis: Dict[str, Any]) -> float:
        """评估出牌价值"""
        score = 0.0
        
        # 根据卡牌类型和当前状况评估
        if card.type == "hexagram":
            score += 0.3  # 卦牌通常价值较高
            
        # 根据卡牌效果评估
        for effect in card.effects or []:
            effect_type = effect.get("type")
            if effect_type == "DAMAGE":
                score += self.decision_weights[AIDecisionWeight.AGGRESSION] * 0.4
            elif effect_type == "HEAL":
                health_ratio = analysis["self_status"]["health_ratio"]
                score += (1.0 - health_ratio) * 0.5
            elif effect_type == "DRAW_CARDS":
                score += self.decision_weights[AIDecisionWeight.RESOURCE] * 0.3
                
        return score

    def _evaluate_position_move(self, action: Dict[str, Any], analysis: Dict[str, Any]) -> float:
        """评估位置移动价值"""
        # 简化评估：根据当前状况选择合适位置
        target_position = action["position"]
        logic = StrategicGameLogic()
        
        if target_position in logic.bagua_positions:
            position_info = logic.bagua_positions[target_position]
            special_effect = position_info["特效"]
            
            if special_effect == "leadership" and analysis["strategic_situation"]["situation"] == "advantageous":
                return 0.3
            elif special_effect == "stability" and analysis["self_status"]["status"] == "critical":
                return 0.4
            elif special_effect == "wisdom" and analysis["self_status"]["dao_ratio"] < 0.5:
                return 0.3
                
        return 0.1

    def _evaluate_strategic_action(self, action: Dict[str, Any], analysis: Dict[str, Any]) -> float:
        """评估策略行动价值"""
        strategy = action["strategy"]
        situation = analysis["strategic_situation"]["situation"]
        
        score = self.decision_weights[AIDecisionWeight.STRATEGY] * 0.5
        
        # 根据当前形势调整策略价值
        if situation == "disadvantageous" and strategy in ["以逸待劳", "声东击西"]:
            score += 0.3
        elif situation == "advantageous" and strategy in ["瞒天过海", "趁火打劫"]:
            score += 0.3
            
        return score

    def _explain_reasoning(self, action: Dict[str, Any], score: float, analysis: Dict[str, Any]) -> str:
        """解释推理过程"""
        action_type = action["action"]
        situation = analysis["strategic_situation"]["situation"]
        
        if action_type == "play_card":
            card_name = action["card"].name
            return f"在{situation}形势下，打出{card_name}可以有效改变局面"
        elif action_type == "meditate":
            return f"当前气值较低，冥想可以恢复资源并调整阴阳平衡"
        elif action_type == "study":
            return f"学习可以增加道行并获得新卡牌，为后续行动做准备"
        elif action_type == "move":
            position = action["position"]
            return f"移动到{position}位可以获得位置优势"
        elif action_type == "strategic_action":
            strategy = action["strategy"]
            return f"使用{strategy}策略可以在当前形势下获得优势"
        
        return "基于当前分析，这是最优选择"

    def _update_memory(self, thought: AIThought, game_state: GameState):
        """更新记忆系统"""
        memory_entry = {
            "turn": game_state.turn,
            "thought": thought,
            "game_state_snapshot": {
                "my_health": game_state.players[self.player_id].health,
                "my_qi": game_state.players[self.player_id].qi,
                "opponents_count": len([p for p in game_state.players.values() if p.id != self.player_id])
            }
        }
        
        self.memory.append(memory_entry)
        
        # 保持记忆大小在合理范围内
        if len(self.memory) > 50:
            self.memory = self.memory[-30:]

def create_ai_player(player_id: str, difficulty: str = "normal") -> EnhancedAIPlayer:
    """创建AI玩家"""
    if difficulty == "easy":
        personality = random.choice([AIPersonality.SCHOLAR, AIPersonality.SAGE])
    elif difficulty == "hard":
        personality = random.choice([AIPersonality.STRATEGIST, AIPersonality.WARRIOR])
    else:  # normal
        personality = random.choice(list(AIPersonality))
    
    return EnhancedAIPlayer(player_id, personality)

def get_ai_action(game_state: GameState, ai_player_id: str, ai_instance: EnhancedAIPlayer = None) -> Dict[str, Any]:
    """获取AI行动"""
    if ai_instance is None:
        ai_instance = create_ai_player(ai_player_id)
    
    try:
        thought = ai_instance.make_decision(game_state)
        
        return {
            "success": True,
            "action": thought.chosen_action,
            "reasoning": thought.reasoning,
            "confidence": thought.confidence,
            "personality": ai_instance.personality.value
        }
    except Exception as e:
        # 降级到简单AI
        return {
            "success": True,
            "action": {"action": "meditate"},
            "reasoning": f"AI决策出错，采用保守策略: {str(e)}",
            "confidence": 0.3,
            "personality": "fallback"
        }