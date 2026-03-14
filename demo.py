#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速演示脚本 - 自动演示游戏流程
"""

import random
random.seed(42)  # 固定种子以便演示

from main import *

def demo():
    game = Game()
    game.select_character(0)  # 选择厨师
    message_log = ["欢迎来到《帝国浮生记》", "目标：存活 30 天，等待川普大驱逐"]

    print("=" * 60)
    print("           帝 国 浮 生 记  -  演示模式")
    print("=" * 60)
    print(f"角色：{game.state.character_name}")
    print(f"描述：{game.character.description}")
    print(f"初始状态：💰${game.state.money} ❤️{game.state.health} 😰{game.state.stress}")
    print("=" * 60)

    # 模拟几天游戏
    while game.state.day <= 5 and not game.state.game_over:
        print(f"\n--- 第 {game.state.day} 天 ---")

        # 执行行动
        actions_to_do = ["1", "1", "5"]  # 刷盘子两次，休息一次
        for action in actions_to_do[:game.state.actions_left]:
            success, result = game.do_action(action)
            print(f"行动：{result}")
            message_log.append(result)

        # 检查事件
        events = game.check_events()
        for event in events:
            print(event)
            message_log.append(event)

        print(f"状态：💰${game.state.money} ❤️{game.state.health} 😰{game.state.stress} 🕵️{game.state.exposure}")

        # 检查结局
        ending = game.check_ending()
        if ending:
            print(f"\n结局：{ending['name']}")
            break

        game.new_day()

    print("\n" + "=" * 60)
    print("演示结束。运行 python main.py 开始完整游戏")
    print("=" * 60)

if __name__ == "__main__":
    demo()
