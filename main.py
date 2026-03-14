# -*- coding: utf-8 -*-
"""
帝国浮生记 - 主游戏循环
模块化架构入口
"""
import random
import time
import json
from blessed import Terminal

# 导入模块
from config import *
from models import GameState, Character, get_all_actions
from systems import EventSystem, EndingSystem, EconomySystem
from ui import draw_game, draw_character_select, draw_ending_screen, draw_death_lecture

term = Terminal()

class Game:
    """游戏主控制器"""

    def __init__(self):
        self.state = GameState()
        self.character = None
        self.event_system = EventSystem()
        self.ending_system = EndingSystem()
        self.economy_system = EconomySystem()
        self.message_log = []
        self.game_active = True

    def start_new_game(self):
        """开始新游戏"""
        self.message_log = ["欢迎来到《帝国浮生记》", "目标：存活 30 天，获得自由"]

        # 角色选择
        self.select_character()

        # 初始化状态
        self.state.day = 1
        self.state.actions_left = ACTIONS_PER_DAY
        self.state.game_over = False
        self.state.events_triggered = []

    def select_character(self):
        """角色选择流程"""
        print(draw_character_select())
        print(term.bold_green + "\n➤ 请选择角色编号 (1-5): " + term.normal, end="")

        try:
            choice = input().strip()
            if not choice:
                choice = "1"

            idx = int(choice) - 1
            self.character = Character.create_random()
            self.state.character_name = self.character.name
            self.state.background = self.character.background
            self.state.location = self.character.location
            self.state.talents = self.character.talents
            self.state.stamina = self.character.stamina
            self.state.sanity = self.character.sanity
            self.state.hunger = self.character.hunger
            self.state.money = self.character.money
            self.state.debt = self.character.debt
            self.state.freedom_index = self.character.freedom_index
            self.state.skills = self.character.skills

            self.message_log.append(f"🎭 你选择了：{self.character.get_summary()}")
            print(term.green + f"\n角色创建成功！" + term.normal)
            time.sleep(0.5)

        except (ValueError, IndexError):
            print(term.red + "\n⚠️ 无效选择，使用随机角色" + term.normal)
            self.character = Character.create_random()
            time.sleep(0.5)

    def game_loop(self):
        """主游戏循环"""
        while self.game_active and not self.state.game_over:
            # 清屏并绘制游戏界面
            available_actions = self.economy_system.get_available_actions(self.state)
            draw_game(self.state, self.message_log, self.character, available_actions)

            # 检查结局
            ending = self.ending_system.check_ending(self.state)
            if ending:
                self.handle_ending(ending)
                break

            # 检查行动
            if self.state.actions_left <= 0:
                self.process_new_day()
                continue

            # 玩家行动
            self.player_turn()

            # 状态检查
            self.state.clamp()
            if not self.state.is_alive():
                self.handle_death()
                break

    def player_turn(self):
        """玩家回合"""
        print(term.green + "\n➤ 请选择行动 (1-6): " + term.normal, end="")

        try:
            action_input = input().strip()
            if action_input.lower() == 'q':
                self.game_active = False
                return

            if not action_input:
                return

            # 获取可用行动
            available_actions = self.economy_system.get_available_actions(self.state)
            if not available_actions:
                self.message_log.append("⚠️ 没有可用行动！")
                return

            # 限制行动数量
            action_idx = min(max(0, int(action_input) - 1), len(available_actions) - 1)
            action = available_actions[action_idx]

            # 执行行动
            success, result, effects = self.economy_system.perform_action(self.state, action.id)
            if success:
                self.state.actions_left -= 1
                self.state.total_actions += 1
                self.message_log.append(result)

                # 应用效果
                for key, value in effects.items():
                    if hasattr(self.state, key):
                        current = getattr(self.state, key)
                        setattr(self.state, key, current + value)
            else:
                self.message_log.append(f"⚠️ {result}")

        except (ValueError, IndexError):
            self.message_log.append("⚠️ 无效输入")
        except KeyboardInterrupt:
            self.game_active = False

    def process_new_day(self):
        """处理新的一天"""
        self.state.day += 1
        self.state.actions_left = ACTIONS_PER_DAY
        self.state.days_survived = self.state.day

        # 显示新一天动画
        print(term.yellow + "\n⏳ 进入新的一天..." + term.normal)
        from ui.animations import loading_animation
        loading_animation("夜晚过去", duration=0.8)

        # 经济系统更新
        self.economy_system.update_daily(self.state)

        # 事件触发
        events = self.event_system.process_events(self.state)
        for event, description, effects in events:
            event_text = f"📌 {event.name}\n{event.description}\n→ {description}"
            self.message_log.append(event_text)

            # 应用事件效果
            for key, value in effects.items():
                if hasattr(self.state, key):
                    current = getattr(self.state, key)
                    if isinstance(current, (int, float)):
                        setattr(self.state, key, current + value)
                    elif isinstance(current, bool) and value is True:
                        setattr(self.state, key, True)
                    elif key == "identity":
                        self.state.identity = value

            print(term.cyan + "📌 事件触发！" + term.normal)
            time.sleep(0.5)

        # 难度阶段提示
        current_phase = self.state.get_phase()
        phase_name = self.state.get_phase_name()
        if self.state.day in [1, 16, 31]:  # 阶段开始
            phase_msg = f"\n⚠️ 【{phase_name}】生存变得更难..."
            self.message_log.append(phase_msg)
            print(term.red + f"⚠️ 进入{phase_name}" + term.normal)
            time.sleep(0.5)

        # 饥饿检查
        if self.state.hunger >= 90:
            self.message_log.append("⚠️ 你饿得头晕眼花...")
            self.state.stamina -= 5

        # 债务检查
        if self.state.debt > 50000:
            self.message_log.append(f"⚠️ 债务已达到 ${self.state.debt}！")

        # 统计更新
        self.state.clamp()

    def handle_ending(self, ending: 'Ending'):
        """处理结局"""
        draw_ending_screen(ending, self.state)

        # 显示说教文本
        lecture = self.ending_system.get_lecture(ending)
        draw_death_lecture(lecture)

        # 显示统计
        stats = (f"📊 游戏统计：存活 {self.state.days_survived} 天 | "
                f"行动 {self.state.total_actions} 次 | "
                f"最高持有 ${self.state.max_money} | "
                f"最终债务 ${self.state.debt}")
        print(f"\n{term.bold}{stats}{term.normal}")

        # 保存成就
        if ending.name not in self.state.achievements_unlocked:
            self.state.achievements_unlocked.append(ending.name)
            print(term.yellow + f"🏆 解锁成就：{ending.name}" + term.normal)

    def handle_death(self):
        """处理死亡"""
        # 随机选择一个死亡结局
        death_endings = [e for e in self.ending_system.endings_by_type["bad"]
                        if "饿死" in e.name or "病死" in e.name or "精神崩溃" in e.name]
        ending = random.choice(death_endings) if death_endings else None

        if ending:
            self.handle_ending(ending)
        else:
            # 默认死亡处理
            print(term.red + "\n💀 GAME OVER - 你没能生存下去" + term.normal)
            draw_death_lecture(self.event_system.get_death_lecture())

    def run(self):
        """运行游戏"""
        try:
            self.start_new_game()
            self.game_loop()
        except KeyboardInterrupt:
            print(term.dim + "\n游戏被中断" + term.normal)
        finally:
            print(term.dim + "\n感谢游玩《帝国浮生记》" + term.normal)
            print(term.dim + "Press Enter to exit..." + term.normal)
            try:
                input()
            except:
                pass

def main():
    """程序入口"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()