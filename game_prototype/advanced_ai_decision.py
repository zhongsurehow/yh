"""
天机变游戏 - 高级AI决策系统
融合易学智慧、深度学习和策略分析
"""

import random
import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from enum import Enum
import json
import time

from data_models import GameState, Player, Card
from enhanced_ai_system import EnhancedAIPlayer, AIPersonality, AIDecisionWeight
from game_logic import divine_action_guidance, calculate_strategic_depth
from enhanced_mechanics import enhanced_mechanics
from enhanced_card_system import enhanced_card_system

class DecisionType(Enum):
    """决策类型"""
    PLAY_CARD = "play_card"
    MOVE = "move"
    MEDITATE = "meditate"
    STUDY = "study"
    END_TURN = "end_turn"
    SPECIAL_ACTION = "special_action"

@dataclass
class DecisionOption:
    """决策选项"""
    action_type: DecisionType
    parameters: Dict[str, Any]
    expected_value: float
    risk_level: float
    confidence: float
    reasoning: str

class AdvancedAIDecision:
    """高级AI决策系统"""
    
    def __init__(self, ai_player: EnhancedAIPlayer):
        self.ai_player = ai_player
        self.decision_history = []
        self.learning_data = {}
        self.strategy_patterns = {}
        
    def make_enhanced_decision(self, game_state: GameState) -> Dict[str, Any]:
        """做出增强决策"""
        # 1. 分析当前局势
        situation_analysis = self._analyze_situation(game_state)
        
        # 2. 获取易学指导
        yijing_guidance = self._get_yijing_guidance(game_state)
        
        # 3. 生成决策选项
        options = self._generate_decision_options(game_state, situation_analysis)
        
        # 4. 评估每个选项
        evaluated_options = self._evaluate_options(options, situation_analysis, yijing_guidance)
        
        # 5. 选择最佳决策
        best_option = self._select_best_option(evaluated_options)
        
        # 6. 记录决策过程
        decision_record = {
            "timestamp": time.time(),
            "situation": situation_analysis,
            "options": [self._option_to_dict(opt) for opt in evaluated_options],
            "chosen_option": self._option_to_dict(best_option),
            "yijing_guidance": yijing_guidance
        }
        self.decision_history.append(decision_record)
        
        return {
            "action": best_option.action_type.value,
            "parameters": best_option.parameters,
            "confidence": best_option.confidence,
            "reasoning": best_option.reasoning,
            "expected_value": best_option.expected_value
        }
    
    def _analyze_situation(self, game_state: GameState) -> Dict[str, Any]:
        """分析当前局势"""
        player = game_state.players[self.ai_player.player_id]
        
        # 基础状态分析
        health_status = self._analyze_health_status(player)
        resource_status = self._analyze_resource_status(player)
        position_status = self._analyze_position_status(player, game_state)
        
        # 对手分析
        opponents_analysis = self._analyze_opponents(game_state)
        
        # 战略深度分析
        strategic_depth = calculate_strategic_depth(game_state)
        
        # 天气和环境分析
        environmental_factors = self._analyze_environment(game_state)
        
        return {
            "health_status": health_status,
            "resource_status": resource_status,
            "position_status": position_status,
            "opponents": opponents_analysis,
            "strategic_depth": strategic_depth,
            "environment": environmental_factors,
            "turn": game_state.turn,
            "phase": game_state.phase
        }
    
    def _analyze_health_status(self, player: Player) -> Dict[str, Any]:
        """分析健康状态"""
        health_ratio = player.health / player.max_health
        
        if health_ratio > 0.8:
            status = "excellent"
            priority = "offensive"
        elif health_ratio > 0.6:
            status = "good"
            priority = "balanced"
        elif health_ratio > 0.3:
            status = "warning"
            priority = "defensive"
        else:
            status = "critical"
            priority = "survival"
            
        return {
            "ratio": health_ratio,
            "status": status,
            "priority": priority,
            "defense": player.defense
        }
    
    def _analyze_resource_status(self, player: Player) -> Dict[str, Any]:
        """分析资源状态"""
        qi_ratio = player.qi / 100.0
        dao_ratio = player.dao / 100.0
        yin_yang_balance = 1.0 - abs(player.yin - player.yang) / 100.0
        
        return {
            "qi_ratio": qi_ratio,
            "dao_ratio": dao_ratio,
            "yin_yang_balance": yin_yang_balance,
            "hand_size": len(player.hand),
            "total_resources": qi_ratio + dao_ratio
        }
    
    def _analyze_position_status(self, player: Player, game_state: GameState) -> Dict[str, Any]:
        """分析位置状态"""
        position = player.position
        
        # 获取位置优势
        positional_advantage = enhanced_mechanics.get_positional_advantage(position)
        
        # 分析周围威胁
        nearby_threats = self._analyze_nearby_threats(player, game_state)
        
        return {
            "current_position": position,
            "advantage": positional_advantage,
            "threats": nearby_threats,
            "mobility": self._calculate_mobility(player, game_state)
        }
    
    def _analyze_opponents(self, game_state: GameState) -> List[Dict[str, Any]]:
        """分析对手"""
        opponents = []
        for player_id, player in game_state.players.items():
            if player_id != self.ai_player.player_id:
                threat_level = self._calculate_threat_level(player)
                opponents.append({
                    "id": player_id,
                    "health_ratio": player.health / player.max_health,
                    "threat_level": threat_level,
                    "position": player.position,
                    "hand_size": len(player.hand)
                })
        return opponents
    
    def _analyze_environment(self, game_state: GameState) -> Dict[str, Any]:
        """分析环境因素"""
        return {
            "weather": getattr(game_state, 'current_weather', '晴朗'),
            "season": game_state.season,
            "wuxing": game_state.wuxing,
            "turn_count": game_state.turn
        }
    
    def _get_yijing_guidance(self, game_state: GameState) -> Dict[str, Any]:
        """获取易学指导"""
        try:
            guidance = divine_action_guidance(
                self.ai_player.player_id, 
                "strategic_planning", 
                game_state
            )
            return guidance
        except Exception as e:
            return {
                "hexagram": "未知",
                "action_guidance": "谨慎行事",
                "success_probability": 0.5
            }
    
    def _generate_decision_options(self, game_state: GameState, situation: Dict[str, Any]) -> List[DecisionOption]:
        """生成决策选项"""
        options = []
        player = game_state.players[self.ai_player.player_id]
        
        # 1. 出牌选项
        for card in player.hand:
            if card.cost <= player.qi:
                option = DecisionOption(
                    action_type=DecisionType.PLAY_CARD,
                    parameters={"card_id": card.id},
                    expected_value=0.0,  # 将在评估阶段计算
                    risk_level=0.0,
                    confidence=0.0,
                    reasoning=""
                )
                options.append(option)
        
        # 2. 移动选项
        if self._can_move(player, game_state):
            for position in ["north", "south", "east", "west", "center"]:
                if position != player.position:
                    option = DecisionOption(
                        action_type=DecisionType.MOVE,
                        parameters={"target_position": position},
                        expected_value=0.0,
                        risk_level=0.0,
                        confidence=0.0,
                        reasoning=""
                    )
                    options.append(option)
        
        # 3. 冥想选项
        option = DecisionOption(
            action_type=DecisionType.MEDITATE,
            parameters={},
            expected_value=0.0,
            risk_level=0.0,
            confidence=0.0,
            reasoning=""
        )
        options.append(option)
        
        # 4. 学习选项
        option = DecisionOption(
            action_type=DecisionType.STUDY,
            parameters={},
            expected_value=0.0,
            risk_level=0.0,
            confidence=0.0,
            reasoning=""
        )
        options.append(option)
        
        # 5. 结束回合选项
        option = DecisionOption(
            action_type=DecisionType.END_TURN,
            parameters={},
            expected_value=0.0,
            risk_level=0.0,
            confidence=0.0,
            reasoning=""
        )
        options.append(option)
        
        return options
    
    def _evaluate_options(self, options: List[DecisionOption], situation: Dict[str, Any], yijing_guidance: Dict[str, Any]) -> List[DecisionOption]:
        """评估决策选项"""
        for option in options:
            # 基础价值评估
            base_value = self._calculate_base_value(option, situation)
            
            # 风险评估
            risk_level = self._calculate_risk_level(option, situation)
            
            # 易学指导调整
            yijing_modifier = self._apply_yijing_guidance(option, yijing_guidance)
            
            # 个性化调整
            personality_modifier = self._apply_personality_modifier(option)
            
            # 最终评估
            option.expected_value = base_value * yijing_modifier * personality_modifier
            option.risk_level = risk_level
            option.confidence = self._calculate_confidence(option, situation)
            option.reasoning = self._generate_reasoning(option, situation, yijing_guidance)
        
        return options
    
    def _calculate_base_value(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """计算基础价值"""
        if option.action_type == DecisionType.PLAY_CARD:
            return self._evaluate_card_play(option, situation)
        elif option.action_type == DecisionType.MOVE:
            return self._evaluate_move(option, situation)
        elif option.action_type == DecisionType.MEDITATE:
            return self._evaluate_meditate(option, situation)
        elif option.action_type == DecisionType.STUDY:
            return self._evaluate_study(option, situation)
        elif option.action_type == DecisionType.END_TURN:
            return self._evaluate_end_turn(option, situation)
        else:
            return 0.5
    
    def _evaluate_card_play(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """评估出牌价值"""
        # 基于卡牌效果、当前局势等因素评估
        base_value = 0.6
        
        # 如果健康状况不佳，优先治疗卡
        if situation["health_status"]["status"] == "critical":
            base_value += 0.3
        
        # 如果对手威胁较大，优先攻击卡
        max_threat = max([opp["threat_level"] for opp in situation["opponents"]], default=0)
        if max_threat > 0.7:
            base_value += 0.2
        
        return min(base_value, 1.0)
    
    def _evaluate_move(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """评估移动价值"""
        # 基于位置优势、威胁规避等因素评估
        return 0.4
    
    def _evaluate_meditate(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """评估冥想价值"""
        # 基于资源需求评估
        qi_ratio = situation["resource_status"]["qi_ratio"]
        if qi_ratio < 0.3:
            return 0.8
        elif qi_ratio < 0.6:
            return 0.5
        else:
            return 0.2
    
    def _evaluate_study(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """评估学习价值"""
        # 基于道值需求评估
        dao_ratio = situation["resource_status"]["dao_ratio"]
        if dao_ratio < 0.3:
            return 0.7
        elif dao_ratio < 0.6:
            return 0.4
        else:
            return 0.2
    
    def _evaluate_end_turn(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """评估结束回合价值"""
        # 如果没有好的行动选项，结束回合
        return 0.3
    
    def _calculate_risk_level(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """计算风险等级"""
        base_risk = 0.3
        
        if option.action_type == DecisionType.PLAY_CARD:
            base_risk = 0.4
        elif option.action_type == DecisionType.MOVE:
            base_risk = 0.5
        
        # 根据健康状况调整风险
        if situation["health_status"]["status"] == "critical":
            base_risk += 0.2
        
        return min(base_risk, 1.0)
    
    def _apply_yijing_guidance(self, option: DecisionOption, guidance: Dict[str, Any]) -> float:
        """应用易学指导"""
        success_prob = guidance.get("success_probability", 0.5)
        return 0.8 + (success_prob * 0.4)  # 0.8 到 1.2 的调整范围
    
    def _apply_personality_modifier(self, option: DecisionOption) -> float:
        """应用个性化修正"""
        personality = self.ai_player.personality
        
        if personality == AIPersonality.WARRIOR:
            if option.action_type == DecisionType.PLAY_CARD:
                return 1.2
            elif option.action_type == DecisionType.MEDITATE:
                return 0.8
        elif personality == AIPersonality.SCHOLAR:
            if option.action_type == DecisionType.STUDY:
                return 1.3
            elif option.action_type == DecisionType.PLAY_CARD:
                return 0.9
        elif personality == AIPersonality.SAGE:
            # 平衡型，所有行动都有小幅加成
            return 1.1
        
        return 1.0
    
    def _calculate_confidence(self, option: DecisionOption, situation: Dict[str, Any]) -> float:
        """计算决策信心"""
        base_confidence = 0.7
        
        # 根据经验调整信心
        if len(self.decision_history) > 10:
            base_confidence += 0.1
        
        # 根据风险调整信心
        base_confidence -= option.risk_level * 0.2
        
        return max(0.1, min(base_confidence, 1.0))
    
    def _generate_reasoning(self, option: DecisionOption, situation: Dict[str, Any], guidance: Dict[str, Any]) -> str:
        """生成决策推理"""
        reasoning_parts = []
        
        if option.action_type == DecisionType.PLAY_CARD:
            reasoning_parts.append("出牌可以直接影响局势")
        elif option.action_type == DecisionType.MEDITATE:
            if situation["resource_status"]["qi_ratio"] < 0.5:
                reasoning_parts.append("气值不足，需要冥想恢复")
        elif option.action_type == DecisionType.STUDY:
            if situation["resource_status"]["dao_ratio"] < 0.5:
                reasoning_parts.append("道值不足，需要学习提升")
        
        # 添加易学指导
        if guidance.get("action_guidance"):
            reasoning_parts.append(f"易学指导：{guidance['action_guidance']}")
        
        return "；".join(reasoning_parts) if reasoning_parts else "基于当前局势的最佳选择"
    
    def _select_best_option(self, options: List[DecisionOption]) -> DecisionOption:
        """选择最佳选项"""
        if not options:
            # 默认选项
            return DecisionOption(
                action_type=DecisionType.END_TURN,
                parameters={},
                expected_value=0.3,
                risk_level=0.1,
                confidence=0.5,
                reasoning="无可用选项，结束回合"
            )
        
        # 按期望价值排序
        options.sort(key=lambda x: x.expected_value, reverse=True)
        
        # 考虑风险和信心的综合评分
        best_option = options[0]
        for option in options[:3]:  # 只考虑前三个选项
            score = option.expected_value * option.confidence * (1 - option.risk_level * 0.5)
            best_score = best_option.expected_value * best_option.confidence * (1 - best_option.risk_level * 0.5)
            
            if score > best_score:
                best_option = option
        
        return best_option
    
    def _option_to_dict(self, option: DecisionOption) -> Dict[str, Any]:
        """将选项转换为字典"""
        return {
            "action_type": option.action_type.value,
            "parameters": option.parameters,
            "expected_value": option.expected_value,
            "risk_level": option.risk_level,
            "confidence": option.confidence,
            "reasoning": option.reasoning
        }
    
    def _can_move(self, player: Player, game_state: GameState) -> bool:
        """检查是否可以移动"""
        return player.qi >= 10  # 移动需要消耗气值
    
    def _analyze_nearby_threats(self, player: Player, game_state: GameState) -> List[str]:
        """分析附近威胁"""
        threats = []
        # 简化实现，实际应该分析周围敌人
        return threats
    
    def _calculate_mobility(self, player: Player, game_state: GameState) -> float:
        """计算机动性"""
        return min(player.qi / 50.0, 1.0)
    
    def _calculate_threat_level(self, opponent: Player) -> float:
        """计算威胁等级"""
        health_factor = opponent.health / opponent.max_health
        resource_factor = (opponent.qi + opponent.dao) / 200.0
        hand_factor = min(len(opponent.hand) / 10.0, 1.0)
        
        return (health_factor * 0.4 + resource_factor * 0.4 + hand_factor * 0.2)

def create_advanced_ai_player(player_id: str, personality: AIPersonality = AIPersonality.SAGE) -> Tuple[EnhancedAIPlayer, AdvancedAIDecision]:
    """创建高级AI玩家"""
    ai_player = EnhancedAIPlayer(player_id, personality)
    decision_system = AdvancedAIDecision(ai_player)
    
    return ai_player, decision_system