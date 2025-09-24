"""
天机变游戏 - 高级AI系统
集成易学智慧、深度学习和策略分析的智能AI
"""

import random
import math
import json
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum
import copy

from data_models import GameState, Player, Card
from authentic_yixue_system import AuthenticYixueSystem, BaguaTrigram, WuxingElement
from enhanced_ai_system import AIPersonality, EnhancedAIPlayer

class AIIntelligenceLevel(Enum):
    """AI智能等级"""
    NOVICE = "初学者"      # 基础AI，随机性较高
    ADEPT = "熟练者"       # 中级AI，有一定策略
    EXPERT = "专家"        # 高级AI，深度分析
    MASTER = "大师"        # 顶级AI，易学智慧
    SAGE = "圣人"          # 传说AI，完美决策

class StrategicThinking:
    """策略思维模式"""
    def __init__(self):
        self.short_term_goals = []    # 短期目标
        self.long_term_strategy = ""  # 长期策略
        self.risk_assessment = 0.5    # 风险评估
        self.opportunity_score = 0.5  # 机会评分
        self.adaptability = 0.5       # 适应性

@dataclass
class AIMemory:
    """AI记忆系统"""
    opponent_patterns: Dict[str, List[str]] = field(default_factory=dict)
    successful_strategies: List[str] = field(default_factory=list)
    failed_strategies: List[str] = field(default_factory=list)
    card_effectiveness: Dict[str, float] = field(default_factory=dict)
    position_preferences: Dict[str, float] = field(default_factory=dict)
    game_history: List[Dict] = field(default_factory=list)

class AdvancedAIPlayer:
    """高级AI玩家"""
    
    def __init__(self, player_id: str, name: str, 
                 personality: AIPersonality = AIPersonality.SAGE,
                 intelligence_level: AIIntelligenceLevel = AIIntelligenceLevel.EXPERT):
        self.player_id = player_id
        self.name = name
        self.personality = personality
        self.intelligence_level = intelligence_level
        
        # 核心系统
        self.yixue_system = AuthenticYixueSystem()
        self.memory = AIMemory()
        self.strategic_thinking = StrategicThinking()
        
        # AI特性
        self.learning_rate = self._get_learning_rate()
        self.creativity_factor = self._get_creativity_factor()
        self.risk_tolerance = self._get_risk_tolerance()
        self.patience_level = self._get_patience_level()
        
        # 决策权重
        self.decision_weights = self._initialize_decision_weights()
        
        # 性格特征影响
        self._apply_personality_traits()
    
    def _get_learning_rate(self) -> float:
        """获取学习速率"""
        rates = {
            AIIntelligenceLevel.NOVICE: 0.1,
            AIIntelligenceLevel.ADEPT: 0.2,
            AIIntelligenceLevel.EXPERT: 0.3,
            AIIntelligenceLevel.MASTER: 0.4,
            AIIntelligenceLevel.SAGE: 0.5
        }
        return rates[self.intelligence_level]
    
    def _get_creativity_factor(self) -> float:
        """获取创造性因子"""
        if self.personality == AIPersonality.SCHOLAR:
            return 0.8
        elif self.personality == AIPersonality.STRATEGIST:
            return 0.7
        elif self.personality == AIPersonality.SAGE:
            return 0.9
        else:
            return 0.6
    
    def _get_risk_tolerance(self) -> float:
        """获取风险承受度"""
        if self.personality == AIPersonality.WARRIOR:
            return 0.8
        elif self.personality == AIPersonality.STRATEGIST:
            return 0.4
        elif self.personality == AIPersonality.SAGE:
            return 0.6
        else:
            return 0.5
    
    def _get_patience_level(self) -> float:
        """获取耐心水平"""
        if self.personality == AIPersonality.SCHOLAR:
            return 0.9
        elif self.personality == AIPersonality.STRATEGIST:
            return 0.8
        elif self.personality == AIPersonality.WARRIOR:
            return 0.3
        else:
            return 0.7
    
    def _initialize_decision_weights(self) -> Dict[str, float]:
        """初始化决策权重"""
        base_weights = {
            "immediate_benefit": 0.3,
            "long_term_strategy": 0.25,
            "risk_mitigation": 0.2,
            "yixue_guidance": 0.15,
            "opponent_prediction": 0.1
        }
        
        # 根据智能等级调整权重
        if self.intelligence_level in [AIIntelligenceLevel.MASTER, AIIntelligenceLevel.SAGE]:
            base_weights["yixue_guidance"] += 0.1
            base_weights["long_term_strategy"] += 0.1
            base_weights["immediate_benefit"] -= 0.2
        
        return base_weights
    
    def _apply_personality_traits(self):
        """应用性格特征"""
        if self.personality == AIPersonality.WARRIOR:
            self.decision_weights["immediate_benefit"] += 0.2
            self.decision_weights["risk_mitigation"] -= 0.1
        elif self.personality == AIPersonality.STRATEGIST:
            self.decision_weights["long_term_strategy"] += 0.2
            self.decision_weights["opponent_prediction"] += 0.1
        elif self.personality == AIPersonality.SCHOLAR:
            self.decision_weights["yixue_guidance"] += 0.15
            self.decision_weights["immediate_benefit"] -= 0.1
        elif self.personality == AIPersonality.SAGE:
            # 平衡所有方面
            for key in self.decision_weights:
                self.decision_weights[key] = 0.2
    
    def make_decision(self, game_state: GameState, available_actions: List[str]) -> str:
        """做出决策"""
        if not available_actions:
            return "end_turn"
        
        # 分析当前局势
        situation_analysis = self._analyze_game_situation(game_state)
        
        # 获取易学指导
        yixue_guidance = self._get_yixue_guidance(game_state, available_actions)
        
        # 评估每个可用行动
        action_scores = {}
        for action in available_actions:
            score = self._evaluate_action(action, game_state, situation_analysis, yixue_guidance)
            action_scores[action] = score
        
        # 选择最佳行动
        best_action = self._select_best_action(action_scores, game_state)
        
        # 学习和记忆更新
        self._update_memory(game_state, best_action)
        
        return best_action
    
    def _analyze_game_situation(self, game_state: GameState) -> Dict[str, Any]:
        """分析游戏局势"""
        player = game_state.players[self.player_id]
        opponents = [p for p in game_state.players.values() if p.id != self.player_id]
        
        analysis = {
            "health_ratio": player.health / player.max_health,
            "qi_level": player.qi,
            "hand_size": len(player.hand),
            "position_advantage": self._calculate_position_advantage(player, game_state),
            "opponent_threat": self._assess_opponent_threat(opponents),
            "game_phase": self._determine_game_phase(game_state),
            "resource_advantage": self._calculate_resource_advantage(player, opponents),
            "board_control": self._assess_board_control(game_state)
        }
        
        return analysis
    
    def _get_yixue_guidance(self, game_state: GameState, available_actions: List[str]) -> Dict[str, Any]:
        """获取易学指导"""
        guidance = {}
        
        for action in available_actions:
            # 为每个行动占卜
            hexagram = self.yixue_system.divine_hexagram("coin")
            action_guidance = self.yixue_system.interpret_hexagram_for_action(hexagram, action)
            guidance[action] = action_guidance
        
        return guidance
    
    def _evaluate_action(self, action: str, game_state: GameState, 
                        situation_analysis: Dict, yixue_guidance: Dict) -> float:
        """评估行动价值"""
        base_score = 0.5
        
        # 即时收益评估
        immediate_score = self._calculate_immediate_benefit(action, game_state)
        
        # 长期策略评估
        strategic_score = self._calculate_strategic_value(action, game_state, situation_analysis)
        
        # 风险评估
        risk_score = self._calculate_risk_score(action, game_state)
        
        # 易学指导评估
        yixue_score = yixue_guidance.get(action, {}).get("success_probability", 0.5)
        
        # 对手预测评估
        opponent_score = self._predict_opponent_response(action, game_state)
        
        # 综合评分
        final_score = (
            immediate_score * self.decision_weights["immediate_benefit"] +
            strategic_score * self.decision_weights["long_term_strategy"] +
            (1 - risk_score) * self.decision_weights["risk_mitigation"] +
            yixue_score * self.decision_weights["yixue_guidance"] +
            opponent_score * self.decision_weights["opponent_prediction"]
        )
        
        # 添加创造性随机因子
        creativity_bonus = random.uniform(-0.1, 0.1) * self.creativity_factor
        final_score += creativity_bonus
        
        return max(0.0, min(1.0, final_score))
    
    def _calculate_immediate_benefit(self, action: str, game_state: GameState) -> float:
        """计算即时收益"""
        player = game_state.players[self.player_id]
        
        if action == "play_card" and player.hand:
            # 评估打牌的即时收益
            return 0.7
        elif action == "move":
            # 评估移动的即时收益
            return 0.5
        elif action == "meditate":
            # 评估冥想的即时收益
            qi_need = (100 - player.qi) / 100
            return qi_need * 0.8
        elif action == "study":
            # 评估学习的即时收益
            hand_need = (7 - len(player.hand)) / 7
            return hand_need * 0.6
        else:
            return 0.3
    
    def _calculate_strategic_value(self, action: str, game_state: GameState, 
                                 situation_analysis: Dict) -> float:
        """计算策略价值"""
        game_phase = situation_analysis["game_phase"]
        
        if game_phase == "early":
            # 早期重视资源积累
            if action in ["meditate", "study"]:
                return 0.8
            else:
                return 0.4
        elif game_phase == "mid":
            # 中期重视位置和控制
            if action in ["move", "play_card"]:
                return 0.7
            else:
                return 0.5
        else:  # late
            # 后期重视直接行动
            if action == "play_card":
                return 0.9
            else:
                return 0.3
    
    def _calculate_risk_score(self, action: str, game_state: GameState) -> float:
        """计算风险评分（越高越危险）"""
        player = game_state.players[self.player_id]
        
        if action == "play_card":
            # 打牌的风险取决于当前状态
            if player.health < 30:
                return 0.7  # 血量低时打牌风险较高
            else:
                return 0.3
        elif action == "move":
            # 移动风险中等
            return 0.4
        else:
            # 其他行动风险较低
            return 0.2
    
    def _predict_opponent_response(self, action: str, game_state: GameState) -> float:
        """预测对手反应"""
        # 基于记忆中的对手模式
        opponent_patterns = self.memory.opponent_patterns
        
        if not opponent_patterns:
            return 0.5  # 没有历史数据时返回中性值
        
        # 简化的对手预测逻辑
        predicted_score = 0.5
        
        for opponent_id, patterns in opponent_patterns.items():
            if action in patterns:
                # 如果对手经常应对这种行动，降低评分
                predicted_score -= 0.1
            else:
                # 如果对手不常应对，提高评分
                predicted_score += 0.1
        
        return max(0.0, min(1.0, predicted_score))
    
    def _select_best_action(self, action_scores: Dict[str, float], game_state: GameState) -> str:
        """选择最佳行动"""
        if not action_scores:
            return "end_turn"
        
        # 根据智能等级决定选择策略
        if self.intelligence_level == AIIntelligenceLevel.SAGE:
            # 圣人级别：总是选择最佳
            return max(action_scores, key=action_scores.get)
        elif self.intelligence_level == AIIntelligenceLevel.MASTER:
            # 大师级别：90%选择最佳
            if random.random() < 0.9:
                return max(action_scores, key=action_scores.get)
        elif self.intelligence_level == AIIntelligenceLevel.EXPERT:
            # 专家级别：80%选择最佳
            if random.random() < 0.8:
                return max(action_scores, key=action_scores.get)
        
        # 加权随机选择
        actions = list(action_scores.keys())
        weights = list(action_scores.values())
        
        # 确保权重为正数
        min_weight = min(weights)
        if min_weight < 0:
            weights = [w - min_weight + 0.1 for w in weights]
        
        return random.choices(actions, weights=weights)[0]
    
    def _update_memory(self, game_state: GameState, chosen_action: str):
        """更新记忆"""
        # 记录游戏状态
        game_snapshot = {
            "turn": game_state.turn,
            "action": chosen_action,
            "player_health": game_state.players[self.player_id].health,
            "player_qi": game_state.players[self.player_id].qi
        }
        self.memory.game_history.append(game_snapshot)
        
        # 限制记忆大小
        if len(self.memory.game_history) > 100:
            self.memory.game_history.pop(0)
    
    def _calculate_position_advantage(self, player: Player, game_state: GameState) -> float:
        """计算位置优势"""
        # A more detailed position advantage calculation
        position_scores = {
            "center": 1.0, # Center is most valuable
            "north": 0.8, "south": 0.8, "east": 0.8, "west": 0.8,
            "northeast": 0.6, "northwest": 0.6, "southeast": 0.6, "southwest": 0.6,
        }

        player_pos_str = str(player.position) # Ensure position is a string key

        # Check for direct mapping (e.g., "center")
        if player_pos_str in position_scores:
            return position_scores[player_pos_str]

        # Check for numeric mapping if player.position is an int
        # This is a fallback and assumes a certain board layout.
        pos_map = {0: "northwest", 1: "north", 2: "northeast", 3: "west", 4: "center", 5: "east", 6: "southwest", 7: "south", 8: "southeast"}
        if isinstance(player.position, int) and player.position in pos_map:
            return position_scores.get(pos_map[player.position], 0.5)

        return 0.5 # Default for unknown positions
    
    def _assess_opponent_threat(self, opponents: List[Player]) -> float:
        """评估对手威胁"""
        if not opponents:
            return 0.0
        
        total_threat = 0.0
        for opponent in opponents:
            threat = (opponent.health / opponent.max_health) * 0.5
            threat += len(opponent.hand) * 0.1
            threat += opponent.qi * 0.01
            total_threat += threat
        
        return total_threat / len(opponents)
    
    def _determine_game_phase(self, game_state: GameState) -> str:
        """判断游戏阶段"""
        if game_state.turn < 5:
            return "early"
        elif game_state.turn < 15:
            return "mid"
        else:
            return "late"
    
    def _calculate_resource_advantage(self, player: Player, opponents: List[Player]) -> float:
        """计算资源优势"""
        if not opponents:
            return 1.0
        
        player_resources = player.qi + len(player.hand) * 10
        avg_opponent_resources = sum(opp.qi + len(opp.hand) * 10 for opp in opponents) / len(opponents)
        
        if avg_opponent_resources == 0:
            return 1.0
        
        return player_resources / avg_opponent_resources
    
    def _assess_board_control(self, game_state: GameState) -> float:
        """评估场面控制"""
        my_score = 0
        opponent_score = 0

        for player in game_state.players.values():
            advantage = self._calculate_position_advantage(player, game_state)
            if player.id == self.player_id:
                my_score += advantage
            else:
                opponent_score += advantage

        # Normalize the score to be between 0 and 1
        total_score = my_score + opponent_score
        if total_score == 0:
            return 0.5 # Avoid division by zero

        return my_score / total_score
    
    def learn_from_game_result(self, game_result: str, final_game_state: GameState):
        """从游戏结果中学习"""
        if game_result == "win":
            # 记录成功策略
            recent_actions = [snapshot["action"] for snapshot in self.memory.game_history[-10:]]
            self.memory.successful_strategies.extend(recent_actions)
        else:
            # 记录失败策略
            recent_actions = [snapshot["action"] for snapshot in self.memory.game_history[-5:]]
            self.memory.failed_strategies.extend(recent_actions)
        
        # 调整决策权重
        self._adjust_decision_weights(game_result)
    
    def _adjust_decision_weights(self, game_result: str):
        """调整决策权重"""
        adjustment = self.learning_rate * (1 if game_result == "win" else -1)
        
        # 根据游戏结果微调权重
        if game_result == "win":
            # 胜利时稍微增强当前策略
            for key in self.decision_weights:
                self.decision_weights[key] += adjustment * 0.1
        else:
            # 失败时调整策略
            self.decision_weights["long_term_strategy"] += adjustment * 0.05
            self.decision_weights["immediate_benefit"] -= adjustment * 0.05
        
        # 确保权重和为1
        total_weight = sum(self.decision_weights.values())
        if total_weight > 0:
            for key in self.decision_weights:
                self.decision_weights[key] /= total_weight

class AIPersonalityFactory:
    """AI性格工厂"""
    
    @staticmethod
    def create_ai_player(player_id: str, difficulty: str = "normal") -> AdvancedAIPlayer:
        """创建AI玩家"""
        personalities = [AIPersonality.SAGE, AIPersonality.WARRIOR, 
                        AIPersonality.SCHOLAR, AIPersonality.STRATEGIST]
        
        intelligence_levels = {
            "easy": AIIntelligenceLevel.NOVICE,
            "normal": AIIntelligenceLevel.ADEPT,
            "hard": AIIntelligenceLevel.EXPERT,
            "master": AIIntelligenceLevel.MASTER,
            "legendary": AIIntelligenceLevel.SAGE
        }
        
        personality = random.choice(personalities)
        intelligence = intelligence_levels.get(difficulty, AIIntelligenceLevel.ADEPT)
        
        names = {
            AIPersonality.SAGE: ["智者", "贤人", "圣者"],
            AIPersonality.WARRIOR: ["勇士", "战神", "武圣"],
            AIPersonality.SCHOLAR: ["学者", "文士", "博士"],
            AIPersonality.STRATEGIST: ["军师", "谋士", "策士"]
        }
        
        name = random.choice(names[personality])
        
        return AdvancedAIPlayer(player_id, name, personality, intelligence)