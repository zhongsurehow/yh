#!/usr/bin/env python3
"""
完整游戏流程测试脚本
测试从游戏创建到结束的完整流程
"""

import socketio
import time
import json

class GameFlowTester:
    def __init__(self, server_url='http://localhost:9000'):
        self.sio = socketio.Client()
        self.server_url = server_url
        self.game_id = None
        self.player_id = None
        self.test_results = []
        
        # 设置事件监听器
        self.setup_event_handlers()
    
    def setup_event_handlers(self):
        """设置事件监听器"""
        
        @self.sio.event
        def connect():
            self.log_result("✅ 连接到服务器成功")
        
        @self.sio.event
        def disconnect():
            self.log_result("🔌 从服务器断开连接")
        
        @self.sio.event
        def game_created(data):
            self.game_id = data.get('game_id')
            self.player_id = data.get('player_id')
            self.log_result(f"✅ 游戏创建成功: {data}")
        
        @self.sio.event
        def player_assignment(data):
            self.log_result(f"✅ 玩家分配: {data}")
        
        @self.sio.event
        def game_started(data):
            self.log_result(f"✅ 游戏开始: {data}")
        
        @self.sio.event
        def game_state_update(data):
            self.log_result(f"📊 游戏状态更新: {json.dumps(data, ensure_ascii=False, indent=2)}")
        
        @self.sio.event
        def turn_started(data):
            self.log_result(f"🎯 回合开始: {data}")
        
        @self.sio.event
        def action_result(data):
            self.log_result(f"⚡ 行动结果: {data}")
        
        @self.sio.event
        def game_ended(data):
            self.log_result(f"🏁 游戏结束: {data}")
        
        @self.sio.event
        def error(data):
            self.log_result(f"❌ 错误: {data}")
    
    def log_result(self, message):
        """记录测试结果"""
        print(message)
        self.test_results.append(message)
    
    def connect_to_server(self):
        """连接到服务器"""
        try:
            self.sio.connect(self.server_url)
            time.sleep(1)  # 等待连接稳定
            return True
        except Exception as e:
            self.log_result(f"❌ 连接失败: {e}")
            return False
    
    def create_game(self, player_name="测试玩家"):
        """创建游戏"""
        self.log_result("🎮 发送创建游戏请求...")
        self.sio.emit('create_game', {'player_name': player_name})
        time.sleep(2)  # 等待响应
        
        if self.game_id:
            return True
        else:
            self.log_result("❌ 游戏创建失败")
            return False
    
    def start_game(self, ai_count=1, ai_difficulty='normal', ai_type='advanced'):
        """开始游戏"""
        if not self.game_id:
            self.log_result("❌ 没有有效的游戏ID")
            return False
        
        self.log_result(f"🚀 发送开始游戏请求 (AI数量: {ai_count})...")
        self.sio.emit('start_game', {
            'game_id': self.game_id,
            'ai_count': ai_count,
            'ai_difficulty': ai_difficulty,
            'ai_type': ai_type
        })
        time.sleep(3)  # 等待游戏开始
        return True
    
    def get_game_state(self):
        """获取游戏状态"""
        if not self.game_id:
            self.log_result("❌ 没有有效的游戏ID")
            return False
        
        self.log_result("📊 请求游戏状态...")
        self.sio.emit('get_game_state', {'game_id': self.game_id})
        time.sleep(1)
        return True
    
    def perform_action(self, action_type, action_data=None):
        """执行游戏行动"""
        if not self.game_id or not self.player_id:
            self.log_result("❌ 没有有效的游戏ID或玩家ID")
            return False
        
        action_payload = {
            'game_id': self.game_id,
            'player_id': self.player_id,
            'action_type': action_type
        }
        
        if action_data:
            action_payload.update(action_data)
        
        self.log_result(f"⚡ 执行行动: {action_type}")
        self.sio.emit('player_action', action_payload)
        time.sleep(2)
        return True
    
    def test_basic_actions(self):
        """测试基本游戏行动"""
        actions_to_test = [
            ('meditate', {}),
            ('study', {}),
            ('end_turn', {})
        ]
        
        for action_type, action_data in actions_to_test:
            self.perform_action(action_type, action_data)
            time.sleep(1)
    
    def disconnect(self):
        """断开连接"""
        self.sio.disconnect()
    
    def run_complete_test(self):
        """运行完整测试流程"""
        self.log_result("=" * 50)
        self.log_result("🧪 开始完整游戏流程测试")
        self.log_result("=" * 50)
        
        # 1. 连接服务器
        if not self.connect_to_server():
            return False
        
        # 2. 创建游戏
        if not self.create_game():
            return False
        
        # 3. 获取初始游戏状态
        self.get_game_state()
        
        # 4. 开始游戏
        if not self.start_game():
            return False
        
        # 5. 获取游戏开始后的状态
        self.get_game_state()
        
        # 6. 测试基本行动
        self.test_basic_actions()
        
        # 7. 再次获取游戏状态
        self.get_game_state()
        
        # 8. 等待一段时间观察AI行动
        self.log_result("⏳ 等待AI行动...")
        time.sleep(5)
        
        # 9. 断开连接
        self.disconnect()
        
        self.log_result("=" * 50)
        self.log_result("🏁 测试完成")
        self.log_result("=" * 50)
        
        return True
    
    def print_summary(self):
        """打印测试总结"""
        success_count = len([r for r in self.test_results if "✅" in r])
        error_count = len([r for r in self.test_results if "❌" in r])
        
        print(f"\n📊 测试总结:")
        print(f"   成功: {success_count}")
        print(f"   错误: {error_count}")
        print(f"   总计: {len(self.test_results)}")

def main():
    """主函数"""
    tester = GameFlowTester()
    
    try:
        tester.run_complete_test()
    except KeyboardInterrupt:
        print("\n⚠️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
    finally:
        tester.print_summary()

if __name__ == "__main__":
    main()