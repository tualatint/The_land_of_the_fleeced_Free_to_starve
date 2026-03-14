#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
事件演示 - 展示游戏的事件系统
"""

import random
random.seed(123)

from main import *

def event_demo():
    print("=" * 60)
    print("           事件系统演示")
    print("=" * 60)

    # 展示所有事件
    print("\n【事件库】共", len(EVENTS), "个事件\n")

    for i, event in enumerate(EVENTS, 1):
        print(f"{i}. {event['name']}")
        print(f"   触发条件：{event['trigger'].__doc__ or '动态判定'}")
        print(f"   MTTH: {event['mtth']}天")
        print(f"   文本：{event['text'][:50]}...")
        print()

    # 模拟一个完整的游戏流程（快速）
    print("\n" + "=" * 60)
    print("           模拟游戏流程（带事件）")
    print("=" * 60)

    game = Game()
    game.select_character(2)  # 选择孕妇
    message_log = []

    print(f"\n角色：{game.state.character_name}")
    print(f"初始：💰${game.state.money} ❤️{game.state.health} 😰{game.state.stress} 📄{game.state.identity}")

    # 模拟到第 20 天（孕妇触发特殊事件）
    while game.state.day <= 25 and not game.state.game_over:
        print(f"\n--- 第 {game.state.day} 天 ---")

        # 自动选择一个行动
        if game.state.money < 500:
            action = "4"  # 乞讨
        elif game.state.health < 50:
            action = "5"  # 休息
        else:
            action = "3"  # 卖惨

        for _ in range(game.state.actions_left):
            success, result = game.do_action(action)
            if "犯罪" in result or "车祸" in result or "被捕" in result:
                print(f"  → {result}")

        # 事件触发
        events = game.check_events()
        for event in events:
            print(f"\n  📌 事件触发！")
            for line in event.split("\n"):
                print(f"     {line}")

        # 检查结局
        ending = game.check_ending()
        if ending:
            print(f"\n结局：{ending['name']}")
            break

        print(f"  状态：💰${game.state.money} ❤️{game.state.health} 😰{game.state.stress}")
        game.new_day()

    print("\n" + "=" * 60)

if __name__ == "__main__":
    event_demo()
