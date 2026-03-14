# -*- coding: utf-8 -*-
"""
角色选择界面 (简化的)
"""
from blessed import Terminal
from models.character import BACKGROUNDS, LOCATIONS, TALENTS, get_background_list, get_location_list

term = Terminal()

def draw_character_select() -> str:
    """绘制角色选择界面"""
    output = []
    output.append(term.bold_cyan + "╔══════════════════════════════════════════════════════════════╗" + term.normal)
    output.append(term.bold_cyan + "║" + term.normal + "  " + term.yellow + "🎭 随机生成角色" + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    output.append(term.bold_cyan + "╠══════════════════════════════════════════════════════════════╣" + term.normal)
    output.append(term.bold_cyan + "║" + term.normal + "  " + term.dim + "系统将为你随机生成一个角色背景..." + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    output.append(term.bold_cyan + "║" + term.normal + "  " + term.dim + "包含：背景 × 地理 × 天赋 的随机组合" + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    output.append(term.bold_cyan + "║" + term.normal + "  " + term.dim + "共计 120+ 种可能组合！" + term.normal + "  " + term.bold_cyan + "║" + term.normal)
    output.append(term.bold_cyan + "╚══════════════════════════════════════════════════════════════╝" + term.normal)
    return "\n".join(output)
