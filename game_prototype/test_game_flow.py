#!/usr/bin/env python3
"""
完整的游戏流程测试
"""
import socketio
import time

def test_complete_flow():
    sio = socketio.Client()
    
    # 测试结果
    results = {
        'connect': False,
        'create_game': False,
        'start_game': False,
        'get_game_state': False,
        'get_available_actions': False
    }
    
    game_id = None
    player_id = None
    
    @sio.event
    def connect():
        print("✅ 连接成功")
        results['connect'] = True
        
        # 创建游戏
        print("🎮 创建游戏...")
        sio.emit('create_game', {'player_name': 'TestPlayer'})
    
    @sio.on('game_created')
    def on_game_created(data):
        nonlocal game_id, player_id
        print(f"✅ 游戏创建成功: {data}")
        results['create_game'] = True
        game_id = data.get('game_id')
        player_id = data.get('player_id')
        
        # 开始游戏
        print(f"🚀 开始游戏 (ID: {game_id})...")
        sio.emit('start_game', {'game_id': game_id, 'ai_count': 1, 'ai_type': 'basic'})
    
    @sio.on('game_started')
    def on_game_started(data):
        print(f"✅ 游戏开始成功: {data}")
        results['start_game'] = True
        
        # 获取游戏状态
        print("📊 获取游戏状态...")
        sio.emit('get_game_state', {'game_id': game_id})
    
    @sio.on('game_state')
    def on_game_state(data):
        print(f"✅ 获取游戏状态成功")
        print(f"   当前玩家: {data.get('current_player', 'N/A')}")
        print(f"   游戏阶段: {data.get('phase', 'N/A')}")
        results['get_game_state'] = True
        
        # 获取可用动作
        print("🎯 获取可用动作...")
        sio.emit('get_available_actions', {'game_id': game_id, 'player_id': player_id})
    
    @sio.on('available_actions')
    def on_available_actions(data):
        print(f"✅ 获取可用动作成功")
        actions = data.get('actions', [])
        if actions is None:
            actions = []
        print(f"   可用动作数量: {len(actions)}")
        if actions:
            print(f"   动作类型: {[action.get('type', 'unknown') for action in actions[:3]]}")
        else:
            print("   暂无可用动作")
        results['get_available_actions'] = True
        
        # 测试完成，断开连接
        sio.disconnect()
    
    @sio.on('error')
    def on_error(data):
        print(f"❌ 错误: {data}")
        sio.disconnect()
    
    @sio.on('disconnect')
    def on_disconnect():
        print("🔌 连接断开")
    
    try:
        # 连接到服务器
        print("🔗 连接到服务器...")
        sio.connect('http://localhost:9000')
        
        # 等待测试完成
        time.sleep(8)
        
        # 输出结果
        print("\n📊 测试结果:")
        for test, passed in results.items():
            status = "✅ 通过" if passed else "❌ 失败"
            print(f"  {test}: {status}")
        
        all_passed = all(results.values())
        print(f"\n🎯 总体结果: {'✅ 所有测试通过' if all_passed else '❌ 部分测试失败'}")
        
        return all_passed
        
    except Exception as e:
        print(f"❌ 测试异常: {e}")
        return False
    finally:
        if sio.connected:
            sio.disconnect()

if __name__ == "__main__":
    success = test_complete_flow()
    exit(0 if success else 1)