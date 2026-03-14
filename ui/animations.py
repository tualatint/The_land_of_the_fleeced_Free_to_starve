# -*- coding: utf-8 -*-
"""
UI 动画模块
处理各种动画效果
"""
import time
import random
from blessed import Terminal
from config import UI_CONFIG

term = Terminal()


def loading_animation(text="加载中", duration=1.0):
    """简单的加载动画"""
    dots = 0
    end_time = time.time() + duration
    while time.time() < end_time:
        dots = (dots + 1) % 4
        print(f"\r{term.dim}{text}{'.' * dots}{' ' * (3 - dots)}{term.normal}", end="", flush=True)
        time.sleep(0.3)
    print("\r" + " " * (len(text) + 3) + "\r", end="", flush=True)


def typewriter_effect(text, delay=UI_CONFIG["ending_typewriter_delay"]):
    """打字机效果"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def fade_in(text, duration=1.0):
    """淡入效果"""
    steps = 10
    delay = duration / steps
    for i in range(steps):
        # 使用256色渐变
        color_code = 232 + i * 2
        print(f"\033[38;5;{color_code}m{text}\033[0m", end="\r", flush=True)
        time.sleep(delay)
    print(f"\033[37m{text}\033[0m")


def fade_out(text, duration=0.5):
    """淡出效果"""
    steps = 10
    delay = duration / steps
    for i in range(steps, 0, -1):
        color_code = 232 + i * 2
        print(f"\033[38;5;{color_code}m{text}\033[0m", end="\r", flush=True)
        time.sleep(delay)
    print(" " * len(text), end="\r")


def shake_text(text, duration=0.5):
    """抖动文字效果"""
    end_time = time.time() + duration
    while time.time() < end_time:
        offset = random.randint(-2, 2)
        print(f"\r{' ' * offset}{text}", end="", flush=True)
        time.sleep(0.05)
    print("\r" + text)


def progress_bar(current, total, width=40):
    """进度条"""
    filled = int(width * current / total)
    bar = "█" * filled + "░" * (width - filled)
    percentage = int(100 * current / total)
    return f"[{bar}] {percentage}%"


def character_select_animation():
    """角色选择动画"""
    print(term.bold_cyan + "╔" + "═" * 62 + "╗" + term.normal)
    print(term.bold_cyan + "║" + term.normal + "  " + term.yellow + "🎭 角色生成中..." + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    print(term.bold_cyan + "╚" + "═" * 62 + "╝" + term.normal)
    loading_animation("生成角色背景", duration=0.8)


def ending_transition():
    """结局转场动画"""
    for i in range(3):
        print(term.bold_blue + "·" * (i + 1) + term.normal, end="\r", flush=True)
        time.sleep(0.2)
    print()


def daily_transition():
    """每日转场动画"""
    moon_phases = ["🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]
    print()
    for phase in moon_phases:
        print(f"\r{term.dim}{phase} 夜晚过去...{term.normal}", end="", flush=True)
        time.sleep(0.15)
    print("\r" + " " * 30 + "\r", end="", flush=True)


def event_trigger_animation(event_name):
    """事件触发动画"""
    print(term.bold_cyan + "╔" + "═" * 62 + "╗" + term.normal)
    print(term.bold_cyan + "║" + term.normal + "  " + term.yellow + f"📌 事件触发: {event_name}" + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    print(term.bold_cyan + "╚" + "═" * 62 + "╝" + term.normal)
    loading_animation("事件处理中", duration=0.5)


def achievement_unlock_animation(achievement_name):
    """成就解锁动画"""
    print(term.bold_yellow + "╔" + "═" * 62 + "╗" + term.normal)
    print(term.bold_yellow + "║" + term.normal + "  " + term.green + f"🏆 成就解锁: {achievement_name}" + term.normal + "  " + term.bold_yellow + "║" + term.normal)
    print(term.bold_yellow + "╚" + "═" * 62 + "╝" + term.normal)
    shake_text("成就解锁！", duration=0.3)


def death_animation():
    """死亡动画"""
    print(term.bold_red + "\n" + "═" * 64 + term.normal)
    print(term.bold_red + "💀 你的生命结束了..." + term.normal)
    print(term.bold_red + "═" * 64 + term.normal)
    fade_out("GAME OVER", duration=0.8)


def freedom_index_animation(current, target):
    """自由指数动画"""
    print(term.bold_cyan + f" свободный индекс: {current} → {target}" + term.normal)
    for i in range(current, target + 1, 5):
        print(f"\r🚀 自由指数增长: {i}", end="", flush=True)
        time.sleep(0.05)
    print("\r" + " " * 40 + "\r", end="", flush=True)
