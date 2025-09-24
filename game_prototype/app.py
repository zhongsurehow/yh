import json
import random
import uuid
import os
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room, leave_room
from datetime import datetime

from data_models import GameState, Card, LogEntry
from models.player_model import Player
from core.base_types import PlayerType
from game_logic import (
    process_player_action, StrategicGameLogic, divine_action_guidance,
    calculate_elemental_bonus, apply_yinyang_balance,
    execute_combo_action, apply_positional_strategy, get_tactical_suggestions,
    calculate_strategic_depth, generate_dynamic_events, change_terrain,
    apply_weather_change, end_turn, apply_damage
)
from enhanced_ai_system import create_ai_player, get_ai_action, EnhancedAIPlayer
from advanced_ai_system import AdvancedAIPlayer, AIPersonalityFactory, AIIntelligenceLevel
from enhanced_mechanics import enhanced_mechanics
from enhanced_card_system import enhanced_card_system
from hexagram_card_manager import hexagram_manager
from improved_game_logic import improved_game_logic

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

# In-memory storage
games: dict[str, any] = {}  # 支持多种游戏状态类型
player_sessions: dict[str, tuple[str, str]] = {} # sid -> (game_id, player_id)
ai_players: dict[str, EnhancedAIPlayer] = {} # 存储AI玩家实例
all_cards: list[Card] = []
daily_hexagram: Card = None

def load_game_data():
    global all_cards
    try:
        # 首先加载64卦数据
        hexagram_cards_data = hexagram_manager.get_all_cards()
        hexagram_cards = [Card(**data) for data in hexagram_cards_data.values()]
        
        # 然后加载基础卡牌数据作为补充
        basic_cards = []
        try:
            base_dir = os.path.dirname(__file__)
            cards_path = os.path.join(base_dir, 'data/cards.json')
            with open(cards_path, 'r', encoding='utf-8') as f:
                cards_data = json.load(f).get('cards', {})
                basic_cards = [Card(**data) for data in cards_data.values()]
        except Exception as e:
            print(f"Warning: Could not load basic cards: {e}")
        
        # 合并所有卡牌，64卦优先
        all_cards = hexagram_cards + basic_cards
        print(f"✅ 成功加载 {len(hexagram_cards)} 张64卦牌 + {len(basic_cards)} 张基础卡牌，总计 {len(all_cards)} 张")
        
        # 打印卡牌分布统计
        rarity_count = {}
        for card in all_cards:
            rarity = getattr(card, 'rarity', 'unknown')
            rarity_count[rarity] = rarity_count.get(rarity, 0) + 1
        
        print("📊 卡牌稀有度分布:")
        for rarity, count in rarity_count.items():
            print(f"   {rarity}: {count}张")
            
    except Exception as e:
        print(f"❌ 加载游戏数据失败: {e}")
        # 使用空列表作为后备
        all_cards = []

def setup_game(num_players: int, player_names: list[str]) -> GameState:
    game_id = f"game_{uuid.uuid4().hex[:8]}"
    players = {f"player_{uuid.uuid4().hex[:6]}": Player(id=f"player_{uuid.uuid4().hex[:6]}", name=name) for name in player_names}
    player_ids = list(players.keys())

    deck = all_cards[:]
    random.shuffle(deck)
    for p in players.values():
        p.hand = [deck.pop() for _ in range(5) if deck]

    return GameState(
        game_id=game_id,
        players=players,
        deck=deck,
        current_player_id=player_ids[0] if player_ids else None,
        status="active"
    )

def select_daily_hexagram():
    global daily_hexagram
    if all_cards:
        daily_hexagram = random.choice(all_cards)
        print(f"Hexagram of the day: {daily_hexagram.name}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/codex')
def codex():
    return render_template('codex.html', all_cards=all_cards)

@app.route('/test_enhanced_api.html')
def test_enhanced_api():
    """提供增强功能API测试页面"""
    from flask import send_from_directory
    import os
    return send_from_directory(os.getcwd(), 'test_enhanced_api.html')

@app.route('/enhanced_features')
def enhanced_features():
    """增强功能演示页面"""
    return render_template('enhanced_features.html')

@app.route('/yijing_tutorial')
def yijing_tutorial():
    """易学教程页面"""
    from yijing_education_system import YijingEducationSystem
    education_system = YijingEducationSystem()
    tutorials = education_system.get_all_tutorials()
    return render_template('yijing_tutorial.html', tutorials=tutorials)

@app.route('/ai_demo')
def ai_demo():
    """AI智慧演示页面"""
    from advanced_ai_decision import AdvancedAIDecisionSystem
    from deep_yijing_system import YijingOracle
    ai_system = AdvancedAIDecisionSystem()
    oracle = YijingOracle()
    return render_template('ai_demo.html', ai_system=ai_system, oracle=oracle)

@app.route('/wisdom_system')
def wisdom_system():
    """智慧系统页面"""
    from wisdom_system import WisdomSystem
    wisdom = WisdomSystem()
    maxims = wisdom.get_all_maxims()
    return render_template('wisdom_system.html', maxims=maxims)

@app.route('/statistics')
def statistics():
    """游戏统计页面"""
    import json
    import os
    
    stats = {}
    try:
        if os.path.exists('player_statistics.json'):
            with open('player_statistics.json', 'r', encoding='utf-8') as f:
                stats = json.load(f)
        if os.path.exists('leaderboard.json'):
            with open('leaderboard.json', 'r', encoding='utf-8') as f:
                leaderboard = json.load(f)
                stats['leaderboard'] = leaderboard
    except Exception as e:
        print(f"Error loading statistics: {e}")
        stats = {'error': str(e)}
    
    return render_template('statistics.html', stats=stats)

@app.route('/practice_mode')
def practice_mode():
    """练习模式页面"""
    return render_template('practice_mode.html', all_cards=all_cards)

@app.route('/leaderboard')
def leaderboard():
    """排行榜页面"""
    import json
    import os
    
    leaderboard_data = {}
    try:
        if os.path.exists('leaderboard.json'):
            with open('leaderboard.json', 'r', encoding='utf-8') as f:
                leaderboard_data = json.load(f)
    except Exception as e:
        print(f"Error loading leaderboard: {e}")
        leaderboard_data = {'error': str(e)}
    
    return render_template('leaderboard.html', leaderboard=leaderboard_data)

@app.route('/game_history')
def game_history():
    """对局历史页面"""
    import json
    import os
    
    history_data = []
    try:
        # 从saves目录读取历史对局
        saves_dir = 'saves'
        if os.path.exists(saves_dir):
            for filename in os.listdir(saves_dir):
                if filename.endswith('.json'):
                    with open(os.path.join(saves_dir, filename), 'r', encoding='utf-8') as f:
                        game_data = json.load(f)
                        history_data.append(game_data)
    except Exception as e:
        print(f"Error loading game history: {e}")
    
    return render_template('game_history.html', history=history_data)

@app.route('/achievements')
def achievements():
    """成就系统页面"""
    import json
    import os
    
    achievements_data = {}
    try:
        if os.path.exists('achievements.json'):
            with open('achievements.json', 'r', encoding='utf-8') as f:
                achievements_data = json.load(f)
    except Exception as e:
        print(f"Error loading achievements: {e}")
        achievements_data = {'error': str(e)}
    
    return render_template('achievements.html', achievements=achievements_data)

@socketio.on('connect')
def handle_connect():
    if daily_hexagram:
        emit('daily_hexagram', daily_hexagram.model_dump())

@socketio.on('create_game')
def handle_create_game(data):
    """创建新游戏"""
    print(f"--- Received create_game event with data: {data} ---")
    print(f"收到创建游戏请求: {data}")
    try:
        player_name = data.get('player_name', '玩家1')
        
        # 生成游戏ID
        game_id = str(uuid.uuid4())[:8]
        
        # 创建人类玩家
        human_player = Player(
            id='human_player',
            name=player_name
        )
        
        # 创建游戏状态
        from models.game_state_model import create_game_state
        game = create_game_state([human_player])
        games[game_id] = game
        
        # 将创建者加入游戏房间
        join_room(game_id)
        player_sessions[request.sid] = (game_id, 'human_player')
        
        # 发送游戏创建成功消息
        emit('game_created', {
            'game_id': game_id,
            'player_id': 'human_player',
            'message': f'游戏创建成功！游戏ID: {game_id}'
        })
        
        # 发送玩家分配信息
        emit('player_assignment', {'player_id': 'human_player'})
        
        print(f"Game created: {game_id} by {player_name}")
        
    except Exception as e:
        emit('error', {'message': f'创建游戏失败: {str(e)}'})
        print(f"Create game error: {e}")

@socketio.on('start_game')
def handle_start_game(data):
    """开始游戏"""
    print(f"--- Received start_game event with data: {data} ---")
    try:
        game_id = data.get('game_id')
        ai_count = data.get('ai_count', 0)  # AI玩家数量
        ai_difficulty = data.get('ai_difficulty', 'normal')  # AI难度
        ai_type = data.get('ai_type', 'advanced')  # 'basic' 或 'advanced'
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        
        # 添加AI玩家
        current_player_count = len(game.players)
        for i in range(ai_count):
            ai_player_id = f"ai_player_{i+1}"
            ai_name = f"AI玩家{i+1}"
            
            # 创建AI玩家数据
            ai_player = Player(
                id=ai_player_id,
                name=ai_name,
                player_type=PlayerType.AI
            )
            
            game.add_player(ai_player)
            
            # 创建AI实例
            if ai_type == 'advanced':
                ai_players[ai_player_id] = AIPersonalityFactory.create_ai_player(ai_player_id, ai_difficulty)
                # 更新AI玩家名称
                ai_player.name = ai_players[ai_player_id].name
            else:
                ai_players[ai_player_id] = create_ai_player(ai_player_id, ai_difficulty)
        
        if len(game.players) < 2:
            emit('error', {'message': '至少需要2名玩家才能开始游戏'})
            return
        
        # 初始化游戏
        game.phase = "playing"
        game.set_current_player(game.players[0])  # 使用set_current_player方法
        
        # 发牌
        for player_id in game.players:
            for _ in range(5):  # 每人发5张牌
                if game.deck:
                    card = game.deck.pop()
                    game.get_player(player_id).hand.append(card)
        
        # 通知所有玩家游戏开始
        ai_info = []
        for pid in game.players:
            if pid.startswith('ai_'):
                ai_obj = ai_players.get(pid)
                if hasattr(ai_obj, 'personality') and hasattr(ai_obj, 'intelligence_level'):
                    ai_info.append({
                        'id': pid,
                        'name': ai_obj.name,
                        'personality': ai_obj.personality.value,
                        'intelligence': ai_obj.intelligence_level.value
                    })
                else:
                    ai_info.append({
                        'id': pid,
                        'name': game.get_player(pid).name,
                        'personality': '基础AI',
                        'intelligence': '标准'
                    })
        
        socketio.emit('game_started', {
            'game_id': game_id,
            'current_player': game.current_player,
            'ai_players': [pid for pid in game.players if pid.startswith('ai_')],
            'ai_info': ai_info
        }, room=game_id)
        
        # 发送游戏状态
        emit_game_state(game_id)
        
        # 如果当前玩家是AI，触发AI行动
        if game.current_player.startswith('ai_'):
            handle_ai_turn(game_id, game.current_player)
        
    except Exception as e:
        emit('error', {'message': f'开始游戏失败: {str(e)}'})
        print(f"Start game error: {e}")

@socketio.on('join_game')
def handle_join_game(data):
    game_id = data.get('game_id')
    game_state = games.get(game_id)
    if not game_state:
        emit('error', {'message': 'Game not found.'})
        return

    assigned_player_ids = {p_id for g_id, p_id in player_sessions.values() if g_id == game_id}
    unassigned_players = [p_id for p_id in game_state.players if p_id not in assigned_player_ids]

    if not unassigned_players:
        emit('error', {'message': 'Game is full.'})
        return

    player_id = unassigned_players[0]
    player_sessions[request.sid] = (game_id, player_id)
    join_room(game_id)
    emit('player_assignment', {'player_id': player_id})
    socketio.emit('game_state_update', game_state.model_dump(), to=game_id)

@socketio.on('player_action')
def handle_player_action(data):
    """处理玩家行动 - 使用改进的游戏逻辑"""
    print(f"--- Received player_action event with data: {data} ---")
    session_data = player_sessions.get(request.sid)
    if not session_data: 
        emit('error', {'message': '未找到会话信息'})
        return
    
    game_id, player_id = session_data
    game_state = games.get(game_id)

    if not game_state:
        emit('error', {'message': '游戏不存在'})
        return
    
    if game_state.status != 'active':
        emit('error', {'message': '游戏未激活'})
        return
    
    if player_id != game_state.current_player_id:
        emit('error', {'message': '不是你的回合'})
        return

    # 使用改进的游戏逻辑处理行动
    updated_game_state, action_result = improved_game_logic.process_player_action(game_state, player_id, data)
    games[game_id] = updated_game_state

    # 发送行动结果
    emit('action_result', {
        'success': action_result.success,
        'message': action_result.message,
        'effects': action_result.effects,
        'cost': action_result.cost
    })

    # 发送游戏状态更新
    socketio.emit('game_state_update', updated_game_state.model_dump(), to=game_id)
    
    # 检查游戏是否结束
    if updated_game_state.status == 'finished':
        socketio.emit('game_over', {
            'winner': updated_game_state.winner,
            'final_scores': {pid: player.dao for pid, player in updated_game_state.players.items()}
        }, to=game_id)

def emit_game_state(game_id: str):
    """发送游戏状态更新"""
    if game_id in games:
        game = games[game_id]
        socketio.emit('game_state_update', game.model_dump(), room=game_id)

def handle_ai_turn(game_id: str, ai_player_id: str):
    """处理AI回合（增强版）"""
    try:
        if game_id not in games or ai_player_id not in ai_players:
            return
        
        game = games[game_id]
        ai_instance = ai_players[ai_player_id]
        
        # 获取AI决策
        ai_decision = get_ai_action(game, ai_player_id, ai_instance)
        
        if ai_decision["success"]:
            action = ai_decision["action"]
            reasoning = ai_decision["reasoning"]
            
            # 增强AI思考过程，包含易学指导
            ai_thoughts = reasoning
            if hasattr(ai_instance, 'yixue_system'):
                try:
                    hexagram = ai_instance.yixue_system.divine_hexagram("coin")
                    guidance = ai_instance.yixue_system.interpret_hexagram_for_action(hexagram, action)
                    ai_thoughts += f"\n卦象指导：{guidance.get('hexagram', '')} - {guidance.get('action_guidance', '')}"
                except:
                    pass
            
            # 广播AI思考过程
            socketio.emit('ai_thinking', {
                'player_id': ai_player_id,
                'reasoning': ai_thoughts,
                'personality': ai_decision["personality"],
                'confidence': ai_decision["confidence"]
            }, room=game_id)
            
            # 延迟执行AI行动，让玩家看到思考过程
            def execute_ai_action():
                try:
                    # 执行AI行动
                    result = process_player_action(game, ai_player_id, action)
                    
                    if result["success"]:
                        # 让AI从行动结果中学习
                        if hasattr(ai_instance, 'learn_from_action_result'):
                            ai_instance.learn_from_action_result(action, result, game)
                        
                        # 广播AI行动结果
                        ai_name = ai_instance.name if hasattr(ai_instance, 'name') else game.get_player(ai_player_id).name
                        socketio.emit('ai_action_executed', {
                            'player_id': ai_player_id,
                            'player_name': ai_name,
                            'action': action,
                            'result': result,
                            'reasoning': reasoning,
                            'thoughts': ai_thoughts
                        }, room=game_id)
                        
                        # 发送更新的游戏状态
                        emit_game_state(game_id)
                        
                        # 检查游戏是否结束
                        if game.phase == "ended":
                            # 让AI从游戏结果中学习
                            if hasattr(ai_instance, 'learn_from_game_result'):
                                game_result = "win" if game.winner == ai_player_id else "lose"
                                ai_instance.learn_from_game_result(game_result, game)
                            
                            socketio.emit('game_over', {
                                'winner': game.winner,
                                'final_scores': {pid: game.get_player(pid).dao for pid in game.players}
                            }, room=game_id)
                        elif game.current_player.startswith('ai_'):
                            # 如果下一个玩家也是AI，继续AI回合
                            handle_ai_turn(game_id, game.current_player)
                    else:
                        # AI行动失败，尝试备用行动
                        backup_action = {"action": "meditate"}
                        process_player_action(game, ai_player_id, backup_action)
                        emit_game_state(game_id)
                        
                except Exception as e:
                    print(f"AI action execution error: {e}")
            
            # 延迟2秒执行，让玩家看到AI思考
            socketio.start_background_task(lambda: socketio.sleep(2) or execute_ai_action())
            
    except Exception as e:
        print(f"AI turn error: {e}")

@socketio.on('request_ai_hint')
def handle_ai_hint(data):
    """为人类玩家提供AI建议"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        # 创建临时AI来提供建议
        temp_ai = create_ai_player(player_id, "normal")
        ai_decision = get_ai_action(game, player_id, temp_ai)
        
        if ai_decision["success"]:
            emit('ai_hint', {
                'suggested_action': ai_decision["action"],
                'reasoning': ai_decision["reasoning"],
                'confidence': ai_decision["confidence"]
            })
        else:
            emit('error', {'message': 'AI建议生成失败'})
            
    except Exception as e:
        emit('error', {'message': f'获取AI建议失败: {str(e)}'})
        print(f"AI hint error: {e}")

@socketio.on('execute_combo')
def handle_combo_action(data):
    """处理连击行动"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        card_indices = data.get('card_indices', [])
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        if game.current_player_id != player_id:
            emit('error', {'message': '不是你的回合'})
            return
        
        # 执行连击
        result = execute_combo_action(game, player_id, card_indices)
        
        if result["success"]:
            # 记录日志
            log_entry = LogEntry(
                player_id=player_id,
                action="combo",
                description=result["message"],
                timestamp=datetime.now()
            )
            game.log.append(log_entry)
            
            # 广播结果
            socketio.emit('combo_executed', {
                'player_id': player_id,
                'result': result
            }, room=game_id)
            
            emit_game_state(game_id)
        else:
            emit('error', {'message': result["message"]})
            
    except Exception as e:
        emit('error', {'message': f'连击执行失败: {str(e)}'})
        print(f"Combo action error: {e}")

@socketio.on('move_position')
def handle_position_move(data):
    """处理位置移动"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        target_position = data.get('target_position')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        if game.current_player_id != player_id:
            emit('error', {'message': '不是你的回合'})
            return
        
        # 执行位置移动
        success = apply_positional_strategy(game, player_id, target_position)
        
        if success:
            # 记录日志
            log_entry = LogEntry(
                player_id=player_id,
                action="move",
                description=f"移动到{target_position}",
                timestamp=datetime.now()
            )
            game.log.append(log_entry)
            
            # 广播结果
            socketio.emit('position_moved', {
                'player_id': player_id,
                'new_position': target_position
            }, room=game_id)
            
            emit_game_state(game_id)
        else:
            emit('error', {'message': '移动失败，气不足或位置无效'})
            
    except Exception as e:
        emit('error', {'message': f'位置移动失败: {str(e)}'})
        print(f"Position move error: {e}")

@socketio.on('get_tactical_advice')
def handle_tactical_advice(data):
    """获取战术建议"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        player = game.get_player(player_id)
        suggestions = get_tactical_suggestions(player, game)
        strategic_depth = calculate_strategic_depth(game)
        
        emit('tactical_advice', {
            'suggestions': suggestions,
            'strategic_depth': strategic_depth,
            'player_id': player_id
        })
        
    except Exception as e:
        emit('error', {'message': f'获取战术建议失败: {str(e)}'})
        print(f"Tactical advice error: {e}")

@socketio.on('change_environment')
def handle_environment_change(data):
    """处理环境变化（地形/天气）"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        change_type = data.get('type')  # 'terrain' or 'weather'
        value = data.get('value')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        player = game.get_player(player_id)
        
        # 检查是否有足够的道值来改变环境
        cost = 20  # 改变环境的基础消耗
        if player.dao < cost:
            emit('error', {'message': '道值不足，无法改变环境'})
            return
        
        player.dao -= cost
        
        if change_type == 'terrain':
            from enhanced_game_mechanics import TerrainType
            try:
                terrain = TerrainType(value)
                change_terrain(game, terrain)
                message = f"地形变为{value}"
            except ValueError:
                emit('error', {'message': '无效的地形类型'})
                return
        elif change_type == 'weather':
            apply_weather_change(game, value)
            message = f"天气变为{value}"
        else:
            emit('error', {'message': '无效的环境变化类型'})
            return
        
        # 记录日志
        log_entry = LogEntry(
            player_id=player_id,
            action="environment_change",
            description=message,
            timestamp=datetime.now()
        )
        game.log.append(log_entry)
        
        # 广播环境变化
        socketio.emit('environment_changed', {
            'player_id': player_id,
            'type': change_type,
            'value': value,
            'message': message
        }, room=game_id)
        
        emit_game_state(game_id)
        
    except Exception as e:
        emit('error', {'message': f'环境变化失败: {str(e)}'})
        print(f"Environment change error: {e}")

@socketio.on('get_dynamic_events')
def handle_dynamic_events(data):
    """获取动态事件"""
    try:
        game_id = data.get('game_id')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        events = generate_dynamic_events(game)
        
        if events:
            # 广播动态事件
            socketio.emit('dynamic_events', {
                'events': events
            }, room=game_id)
            
            # 记录事件到日志
            for event in events:
                log_entry = LogEntry(
                    player_id="system",
                    action="dynamic_event",
                    description=event.get('message', '动态事件发生'),
                    timestamp=datetime.now()
                )
                game.log.append(log_entry)
        
    except Exception as e:
        emit('error', {'message': f'获取动态事件失败: {str(e)}'})
        print(f"Dynamic events error: {e}")

@socketio.on('get_combo_suggestions')
def handle_get_combo_suggestions(data):
    """获取连击建议"""
    try:
        game_id, player_id = player_sessions.get(request.sid, (None, None))
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        player = game.players.get(player_id)
        if not player:
            emit('error', {'message': '玩家不存在'})
            return
        
        # 获取连击建议
        suggestions = enhanced_card_system.get_combo_suggestions(player.hand)
        
        emit('combo_suggestions', {
            'suggestions': suggestions
        })
        
    except Exception as e:
        emit('error', {'message': f'获取连击建议失败: {str(e)}'})
        print(f"Combo suggestions error: {e}")

@socketio.on('get_weather_info')
def handle_get_weather_info(data):
    """获取当前天气信息"""
    try:
        game_id, player_id = player_sessions.get(request.sid, (None, None))
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        weather_info = getattr(game, 'weather', None)
        
        emit('weather_info', {
            'weather': weather_info
        })
        
    except Exception as e:
        emit('error', {'message': f'获取天气信息失败: {str(e)}'})
        print(f"Weather info error: {e}")

@socketio.on('get_strategic_depth')
def handle_get_strategic_depth(data):
    """获取战略深度分析"""
    try:
        game_id, player_id = player_sessions.get(request.sid, (None, None))
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        player = game.players.get(player_id)
        if not player:
            emit('error', {'message': '玩家不存在'})
            return
        
        # 计算战略深度
        depth_analysis = calculate_strategic_depth(game, player_id)
        
        emit('strategic_depth', {
            'analysis': depth_analysis
        })
        
    except Exception as e:
        emit('error', {'message': f'获取战略深度失败: {str(e)}'})
        print(f"Strategic depth error: {e}")

@socketio.on('simulate_card_effect')
def handle_simulate_card_effect(data):
    """模拟卡牌效果"""
    try:
        game_id, player_id = player_sessions.get(request.sid, (None, None))
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        player = game.players.get(player_id)
        if not player:
            emit('error', {'message': '玩家不存在'})
            return
        
        card_id = data.get('card_id')
        target_id = data.get('target_id')
        
        # 模拟卡牌效果
        simulation_result = enhanced_card_system.simulate_card_effect(
            card_id, player, game, target_id
        )
        
        emit('card_effect_simulation', {
            'result': simulation_result
        })
        
    except Exception as e:
        emit('error', {'message': f'模拟卡牌效果失败: {str(e)}'})
        print(f"Card effect simulation error: {e}")

@socketio.on('get_enhanced_card_info')
def handle_get_enhanced_card_info(data):
    """获取增强卡牌信息"""
    try:
        card_id = data.get('card_id')
        if not card_id:
            emit('error', {'message': '缺少卡牌ID'})
            return
        
        # 获取增强卡牌信息
        enhanced_info = enhanced_card_system.get_enhanced_card_info(card_id)
        
        emit('enhanced_card_info', {
            'card_info': enhanced_info
        })
        
    except Exception as e:
        emit('error', {'message': f'获取增强卡牌信息失败: {str(e)}'})
        print(f"Enhanced card info error: {e}")

@socketio.on('get_game_state')
def handle_get_game_state(data):
    """获取游戏状态"""
    try:
        game_id = data.get('game_id')
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        emit('game_state', game.model_dump())
        
    except Exception as e:
        emit('error', {'message': f'获取游戏状态失败: {str(e)}'})
        print(f"Get game state error: {e}")

@socketio.on('get_available_actions')
def handle_get_available_actions(data):
    """获取可用行动"""
    try:
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        
        if not game_id or game_id not in games:
            emit('error', {'message': '游戏不存在'})
            return
        
        game = games[game_id]
        if player_id not in game.players:
            emit('error', {'message': '玩家不存在'})
            return
        
        # 使用改进的游戏逻辑获取可用行动
        available_actions = improved_game_logic.get_available_actions(game, player_id)
        
        emit('available_actions', {
            'actions': available_actions,
            'player_id': player_id
        })
        
    except Exception as e:
        emit('error', {'message': f'获取可用行动失败: {str(e)}'})
        print(f"Get available actions error: {e}")

# ==================== 64卦相关API ====================

@socketio.on('get_hexagram_cards')
def handle_get_hexagram_cards(data):
    """获取64卦牌列表"""
    try:
        filter_type = data.get('filter_type', 'all')
        filter_value = data.get('filter_value', '')
        
        if filter_type == 'all':
            cards = list(hexagram_manager.get_all_cards().values())
        elif filter_type == 'rarity':
            cards = hexagram_manager.get_cards_by_rarity(filter_value)
        elif filter_type == 'element':
            cards = hexagram_manager.get_cards_by_element(filter_value)
        elif filter_type == 'trigram':
            cards = hexagram_manager.get_cards_by_trigram(filter_value)
        elif filter_type == 'wuxing':
            cards = hexagram_manager.get_cards_by_wuxing(filter_value)
        elif filter_type == 'season':
            cards = hexagram_manager.get_seasonal_cards(filter_value)
        elif filter_type == 'search':
            cards = hexagram_manager.search_cards(filter_value)
        else:
            cards = list(hexagram_manager.get_all_cards().values())
        
        emit('hexagram_cards', {
            'cards': cards,
            'total': len(cards),
            'filter_applied': f"{filter_type}:{filter_value}" if filter_value else filter_type
        })
        
    except Exception as e:
        emit('error', {'message': f'获取64卦牌失败: {str(e)}'})
        print(f"Get hexagram cards error: {e}")

@socketio.on('get_hexagram_by_number')
def handle_get_hexagram_by_number(data):
    """根据卦序获取卦牌"""
    try:
        number = data.get('number')
        if not number:
            emit('error', {'message': '缺少卦序号'})
            return
        
        card = hexagram_manager.get_card_by_number(int(number))
        if card:
            emit('hexagram_card', {'card': card})
        else:
            emit('error', {'message': f'未找到第{number}卦'})
        
    except Exception as e:
        emit('error', {'message': f'获取卦牌失败: {str(e)}'})
        print(f"Get hexagram by number error: {e}")

@socketio.on('analyze_deck')
def handle_analyze_deck(data):
    """分析卡组"""
    try:
        deck = data.get('deck', [])
        if not deck:
            emit('error', {'message': '卡组为空'})
            return
        
        analysis = hexagram_manager.analyze_deck(deck)
        synergies = hexagram_manager.check_card_synergy(deck)
        
        emit('deck_analysis', {
            'analysis': analysis,
            'synergies': synergies,
            'deck_size': len(deck)
        })
        
    except Exception as e:
        emit('error', {'message': f'分析卡组失败: {str(e)}'})
        print(f"Analyze deck error: {e}")

@socketio.on('get_card_recommendations')
def handle_get_card_recommendations(data):
    """获取卡牌推荐"""
    try:
        player_deck = data.get('deck', [])
        game_id = data.get('game_id')
        
        game_state = games.get(game_id) if game_id else None
        recommendations = hexagram_manager.get_card_recommendations(player_deck, game_state)
        
        emit('card_recommendations', {
            'recommendations': recommendations,
            'total': len(recommendations)
        })
        
    except Exception as e:
        emit('error', {'message': f'获取推荐失败: {str(e)}'})
        print(f"Get card recommendations error: {e}")

@socketio.on('create_starter_deck')
def handle_create_starter_deck(data):
    """创建新手卡组"""
    try:
        difficulty = data.get('difficulty', 'normal')
        starter_deck = hexagram_manager.create_starter_deck(difficulty)
        
        # 获取卡牌详细信息
        deck_cards = []
        for card_id in starter_deck:
            card = hexagram_manager.get_card_by_id(card_id)
            if card:
                deck_cards.append(card)
        
        emit('starter_deck', {
            'deck': deck_cards,
            'deck_ids': starter_deck,
            'difficulty': difficulty,
            'total_cards': len(deck_cards)
        })
        
    except Exception as e:
        emit('error', {'message': f'创建新手卡组失败: {str(e)}'})
        print(f"Create starter deck error: {e}")

@socketio.on('generate_random_deck')
def handle_generate_random_deck(data):
    """生成随机卡组"""
    try:
        size = data.get('size', 20)
        rarity_weights = data.get('rarity_weights', {
            "common": 0.4,
            "uncommon": 0.3,
            "rare": 0.2,
            "legendary": 0.1
        })
        
        random_deck = hexagram_manager.generate_random_deck(size, rarity_weights)
        
        # 获取卡牌详细信息
        deck_cards = []
        for card_id in random_deck:
            card = hexagram_manager.get_card_by_id(card_id)
            if card:
                deck_cards.append(card)
        
        emit('random_deck', {
            'deck': deck_cards,
            'deck_ids': random_deck,
            'size': size,
            'total_cards': len(deck_cards)
        })
        
    except Exception as e:
        emit('error', {'message': f'生成随机卡组失败: {str(e)}'})
        print(f"Generate random deck error: {e}")

@app.route('/api/hexagram/<int:number>')
def api_get_hexagram(number):
    """REST API: 获取指定卦象"""
    try:
        card = hexagram_manager.get_card_by_number(number)
        if card:
            return jsonify({'success': True, 'card': card})
        else:
            return jsonify({'success': False, 'message': f'未找到第{number}卦'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/hexagrams')
def api_get_all_hexagrams():
    """REST API: 获取所有卦象"""
    try:
        cards = hexagram_manager.get_all_cards()
        metadata = hexagram_manager.get_metadata()
        return jsonify({
            'success': True, 
            'cards': cards,
            'metadata': metadata,
            'total': len(cards)
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    load_game_data()
    select_daily_hexagram()
    # The app should be run with a production-ready server like Gunicorn,
    # so we don't need the debug flags here.
    socketio.run(app, host='0.0.0.0', port=9000, allow_unsafe_werkzeug=True)
