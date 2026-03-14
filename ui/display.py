# -*- coding: utf-8 -*-
"""
UI 渲染模块
负责终端界面绘制
"""
import time
from typing import List
from blessed import Terminal
term = Terminal()

# ═══════════════════════════════════════════════════════════════
# 场景装饰
# ═══════════════════════════════════════════════════════════════
SCENE_DECORATIONS = {
    "home": """
    ╭────────────────────────────────────────────────────╮
    │  🛏️ 破旧床垫  🗑️ 垃圾桶  📱 旧手机                │
    │  ╰────────────────────────────────────────────────╯
    │  🌙 夜晚，地下室的灯光昏暗                          │
    ╰────────────────────────────────────────────────────╯
    """,
    "kitchen": """
    ╭────────────────────────────────────────────────────╮
    │  🍳 🍳 🍳 🍳  蒸汽弥漫的后厨                       │
    │  [洗碗池] [垃圾桶] [冰箱] [灶台]                    │
    ╰────────────────────────────────────────────────────╯
    """,
    "street": """
    ╭────────────────────────────────────────────────────╮
    │  🏙️ 街景: 🚗 🚕 🏪 🏢                              │
    │  👤 👤 👤 👤 👤 👤 👤 👤 👤 👤 👤 👤 👤             │
    ╰────────────────────────────────────────────────────╯
    """,
    "internet": """
    ╭────────────────────────────────────────────────────╮
    │  📱 TikTok  📱 YouTube  📱 Twitter                 │
    │  💰 💰 💰 💰 💰 💰 💰 💰 💰 💰 💰 💰 💰 💰           │
    ╰────────────────────────────────────────────────────╯
    """,
    "hospital": """
    ╭────────────────────────────────────────────────────╮
    │  🏥 医院: 🩺 💉 📋                                  │
    │  [护士站] [急诊室] [缴费处]                         │
    ╰────────────────────────────────────────────────────╯
    """,
}


def get_scene_decoration(state, last_action: str = "") -> str:
    """根据状态返回场景装饰"""
    # 根据行动返回场景
    if "chef" in last_action or "dishwasher" in last_action:
        return SCENE_DECORATIONS["kitchen"]
    elif "stream_pity" in last_action or "forum_fight" in last_action:
        return SCENE_DECORATIONS["internet"]
    elif "beg" in last_action or "delivery" in last_action:
        return SCENE_DECORATIONS["street"]
    elif "hospital" in last_action:
        return SCENE_DECORATIONS["hospital"]

    # 默认场景
    return SCENE_DECORATIONS["home"]


# ═══════════════════════════════════════════════════════════════
# 游戏界面渲染
# ═══════════════════════════════════════════════════════════════
def draw_header(day: int, max_days: int = 30) -> str:
    """绘制头部"""
    title = "帝 国 浮 生 记 2.0"
    subtitle = "Surviving the American Dream"
    day_info = f"Day: {day}/{max_days} | 自由指数: {50}/100"

    header = f"""
{term.bold_cyan}╔══════════════════════════════════════════════════════════════╗{term.normal}
{term.bold_cyan}║{term.normal}  {term.yellow}{title:^54}{term.normal}  {term.bold_cyan}║{term.normal}
{term.bold_cyan}║{term.normal}  {term.dim}{subtitle:^54}{term.normal}  {term.bold_cyan}║{term.normal}
{term.bold_cyan}║{term.normal}  {term.red}{day_info:^54}{term.normal}  {term.bold_cyan}║{term.normal}
{term.bold_cyan}╠══════════════════════════════════════════════════════════════╣{term.normal}"""
    return header


def draw_status_bar(state) -> str:
    """绘制状态栏"""
    # 颜色根据状态变化
    money_color = term.green if state.money >= 2000 else (term.yellow if state.money >= 500 else term.red)
    stamina_color = term.green if state.stamina >= 60 else (term.yellow if state.stamina >= 30 else term.red)
    sanity_color = term.green if state.sanity <= 50 else (term.yellow if state.sanity <= 80 else term.red)
    hunger_color = term.green if state.hunger <= 40 else (term.yellow if state.hunger <= 70 else term.red)
    debt_color = term.green if state.debt <= 10000 else (term.yellow if state.debt <= 30000 else term.red)

    status = (f"{term.bold}💰 {money_color}${state.money:>6}{term.normal}  "
              f"💪 {stamina_color}{state.stamina:>3}/100{term.normal}  "
              f"🧠 {sanity_color}{state.sanity:>3}/100{term.normal}  "
              f"🍖 {hunger_color}{state.hunger:>3}/100{term.normal}  "
              f"💰 {debt_color}${state.debt}{term.normal}")

    return f"{term.bold_cyan}║{term.normal}  {status}  {term.bold_cyan}║{term.normal}"


def draw_character_info(character, state) -> List[str]:
    """绘制角色信息"""
    lines = []

    # 角色卡片
    char_line = f"🎭 {term.bold}{character.name}{term.normal} | 📍 {character.location}"
    lines.append(f"{term.bold_cyan}║{term.normal}  {term.dim}{char_line[:54]}{term.normal}  {term.bold_cyan}║{term.normal}")

    # 天赋显示
    talents = " | ".join(character.talents) if character.talents else "无"
    talent_line = f"🎯 天赋：{talents}"
    lines.append(f"{term.bold_cyan}║{term.normal}  {term.dim}{talent_line[:54]}{term.normal}  {term.bold_cyan}║{term.normal}")

    # 描述
    desc_line = f"📝 {character.description}"
    lines.append(f"{term.bold_cyan}║{term.normal}  {term.dim}{desc_line[:54]}{term.normal}  {term.bold_cyan}║{term.normal}")

    return lines


def draw_actions_menu(available_actions: List, actions_left: int) -> List[str]:
    """绘制行动菜单"""
    lines = []

    # 从 config 导入
    from config import ACTIONS_PER_DAY

    lines.append(f"{term.bold_cyan}║{term.normal}  {term.yellow}【今日行动】{term.normal} (剩余：{actions_left}/{ACTIONS_PER_DAY})  {term.bold_cyan}║{term.normal}")

    for i, action in enumerate(available_actions, 1):
        if i > 6:  # 限制显示6个行动
            break
        line = f"{term.bold_cyan}║{term.normal}    {term.green}[{i}]{term.normal} {action.name} {term.dim}{action.description}{term.normal}  {term.bold_cyan}║{term.normal}"
        lines.append(line)

    return lines


def draw_message_log(message_log: List[str]) -> List[str]:
    """绘制消息日志"""
    lines = []
    lines.append(f"{term.bold_cyan}║{term.normal}  {term.yellow}【消息日志】{term.normal}  {term.bold_cyan}║{term.normal}")

    # 显示最近4条消息
    for msg in message_log[-4:]:
        display_msg = msg[:62]
        lines.append(f"{term.bold_cyan}║{term.normal}  {display_msg}  {term.bold_cyan}║{term.normal}")

    return lines


def draw_footer() -> str:
    """绘制页脚"""
    return f"{term.bold_cyan}╚══════════════════════════════════════════════════════════════╝{term.normal}"


def draw_game(state, message_log: List[str], character, available_actions: List = None):
    """绘制完整游戏界面"""
    from utils.helpers import clear_screen
    clear_screen()

    print(draw_header(state.day))
    print(draw_status_bar(state))

    # 角色信息
    for line in draw_character_info(character, state):
        print(line)

    # 场景装饰
    scene = get_scene_decoration(state, state.last_action)
    scene_lines = scene.strip().split("\n")
    for line in scene_lines:
        if line.strip():
            print(f"{term.bold_cyan}║{term.normal}  {term.dim}{line[:54]:<54}{term.normal}  {term.bold_cyan}║{term.normal}")

    print(f"{term.bold_cyan}╠══════════════════════════════════════════════════════════════╣{term.normal}")

    # 行动菜单
    if available_actions is None:
        available_actions = []
    for line in draw_actions_menu(available_actions, state.actions_left):
        print(line)

    print(f"{term.bold_cyan}╠══════════════════════════════════════════════════════════════╣{term.normal}")

    # 消息日志
    for line in draw_message_log(message_log):
        print(line)

    print(draw_footer())


def draw_ending_screen(ending, state):
    """绘制结局屏幕"""
    from utils.helpers import clear_screen
    clear_screen()

    # 艺术字根据结局类型
    if ending.ending_type == "bad":
        art = term.red + """
   _____          __  __ ______    ______      ________ _____
  / ____|   /\   |  \/  |  ____|  / __ \ \    / /  ____|  __ \
 | |  __   /  \  | \  / | |__    | |  | \ \  / /| |__  | |__) |
 | | |_ | / /\ \ | |\/| |  __|   | |  | |\ \/ / |  __| |  _  /
 | |__| |/ ____ \| |  | | |____  | |__| | \  /  | |____| | \ \
  \_____/_/    \_\_|  |_|______|  \____/   \/   |______|_|  \_\\
        """ + term.normal
    elif ending.ending_type == "hidden":
        art = term.yellow + """
   __  __             _        _
  |  \/  | __ _ _ __ | | _____| |_
  | |\/| |/ _` | '_ \| |/ / _ \ __|
  | |  | | (_| | | | |   <  __/ |_
  |_|  |_|\__,_|_| |_|_|\_\___|\__|
        """ + term.normal
    else:
        art = term.green + """
   _____ ____  _   _  _____ _______ _____ ____  _   _  _____
  / ____/ __ \| \ | |/ ____|__   __|_   _/ __ \| \ | |/ ____|
 | |   | |  | |  \| | |       | |    | || |  | |  \| | (___
 | |   | |  | | . ` | |       | |    | || |  | | . ` |\___ \
 | |___| |__| | |\  | |____   | |   _| || |__| | |\  |____) |
  \_____\____/|_| \_|\_____|  |_|  |_____\____/|_| \_|_____/
        """ + term.normal

    print(art)
    time.sleep(0.5)

    print(term.bold_cyan)
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║                    游 戏 结 束                              ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print("║")
    for line in ending.text.split("\n"):
        print(f"║  {line}")
    print("║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print(term.normal)


def draw_death_lecture(lecture: str):
    """绘制死亡说教"""
    print(term.bold_magenta + "\n" + "═" * 64 + term.normal)
    print(term.bold_magenta + "🎓 自由的说教" + term.normal)
    print(term.dim + lecture + term.normal)
    print(term.bold_magenta + "═" * 64 + term.normal)
