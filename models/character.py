# -*- coding: utf-8 -*-
"""
角色系统模块
"""
from dataclasses import dataclass, field
from typing import List, Dict, Tuple
import random


# ═══════════════════════════════════════════════════════════════
# 背景定义
# ═══════════════════════════════════════════════════════════════
BACKGROUNDS = {
    "前程序员": {
        "description": "在国内写代码，现在在这边刷盘子",
        "stamina": 60,
        "sanity": 50,
        "hunger": 20,
        "money": 3000,
        "debt": 15000,
        "skills": ["键盘斗士"],
        "freedom_index": 40,
    },
    "前教师": {
        "description": "教了一辈子书，现在连自己都教不了",
        "stamina": 50,
        "sanity": 70,
        "hunger": 10,
        "money": 2000,
        "debt": 12000,
        "skills": ["口才"],
        "freedom_index": 50,
    },
    "前小店主": {
        "description": "在国内有店面，现在给别人打工",
        "stamina": 65,
        "sanity": 55,
        "hunger": 15,
        "money": 5000,
        "debt": 20000,
        "skills": ["算盘"],
        "freedom_index": 35,
    },
    "前厨师": {
        "description": "在国内掌勺，现在在这边洗盘子",
        "stamina": 80,
        "sanity": 60,
        "hunger": 10,
        "money": 4000,
        "debt": 10000,
        "skills": ["厨艺"],
        "freedom_index": 45,
    },
    "前农民": {
        "description": "种了一辈子地，现在在别人的地里打工",
        "stamina": 90,
        "sanity": 65,
        "hunger": 20,
        "money": 1000,
        "debt": 8000,
        "skills": ["铁胃"],
        "freedom_index": 55,
    },
}


# ═══════════════════════════════════════════════════════════════
# 地理开局
# ═══════════════════════════════════════════════════════════════
LOCATIONS = {
    "自由港": {
        "description": "大城市，机会多但消费高",
        "difficulty": "简单",
        "modifier": 0.8,
        "events_bonus": ["工作机会", "同胞互助"],
    },
    "锈带城": {
        "description": "老工业区，衰败但有生机",
        "difficulty": "普通",
        "modifier": 1.0,
        "events_bonus": ["灰产", "黑市"],
    },
    "边陲镇": {
        "description": "边境小镇，危险但自由",
        "difficulty": "困难",
        "modifier": 1.3,
        "events_bonus": ["偷渡", "犯罪"],
    },
}


# ═══════════════════════════════════════════════════════════════
# 天赋定义
# ═══════════════════════════════════════════════════════════════
TALENTS = {
    "键盘斗士": {
        "description": "网络收益 +30%",
        "effect": {"network_income": 1.3},
    },
    "铁胃": {
        "description": "食物消耗 -30%，饥饿增长 -20%",
        "effect": {"food_cost": 0.7, "hunger_growth": 0.8},
    },
    "夜猫子": {
        "description": "夜间工作收益 +20%，体力恢复 -10%",
        "effect": {"night_income": 1.2, "stamina_recover": 0.9},
    },
    "幸运儿": {
        "description": "好运事件概率 +20%",
        "effect": {"luck": 1.2},
    },
    "社恐": {
        "description": "社交事件压力 +10%，独处恢复 +20%",
        "effect": {"social_stress": 1.1, "solo_recover": 1.2},
    },
    "赌狗": {
        "description": "黑市交易优惠 20%，赌博收益 +10%",
        "effect": {"black_market_discount": 0.8, "gambling": 1.1},
    },
    "理想主义者": {
        "description": "精神值恢复 +20%，自由指数增长 +10%",
        "effect": {"sanity_recover": 1.2, "freedom_gain": 1.1},
    },
    "投机者": {
        "description": "灰产收益 +25%，被抓概率 +15%",
        "effect": {"gray_income": 1.25, "bust_chance": 1.15},
    },
    "老油条": {
        "description": "工作经验积累 +30%",
        "effect": {"exp_gain": 1.3},
    },
    "透明人": {
        "description": "曝光度增长 -30%，存在感降低",
        "effect": {"exposure_growth": 0.7},
    },
}


@dataclass
class Character:
    """角色类"""
    name: str = ""
    background: str = ""
    location: str = ""
    talents: List[str] = field(default_factory=list)

    # 初始属性
    stamina: int = 80
    sanity: int = 60
    hunger: int = 0
    money: int = 0
    debt: int = 10000
    freedom_index: int = 50

    # 技能
    skills: List[str] = field(default_factory=list)

    # 描述
    description: str = ""

    @classmethod
    def create_random(cls) -> 'Character':
        """随机生成角色"""
        background = random.choice(list(BACKGROUNDS.keys()))
        location = random.choice(list(LOCATIONS.keys()))

        # 随机选择 1-2 个天赋
        num_talents = random.choice([1, 2])
        talents = random.sample(list(TALENTS.keys()), num_talents)

        return cls.create(background, location, talents)

    @classmethod
    def create(cls, background: str, location: str, talents: List[str]) -> 'Character':
        """创建角色"""
        bg_data = BACKGROUNDS.get(background, BACKGROUNDS["前厨师"])

        char = cls(
            name="润人",
            background=background,
            location=location,
            talents=talents,
            stamina=bg_data["stamina"],
            sanity=bg_data["sanity"],
            hunger=bg_data["hunger"],
            money=bg_data["money"],
            debt=bg_data["debt"],
            freedom_index=bg_data["freedom_index"],
            skills=bg_data["skills"].copy(),
        )

        # 应用地点修正
        loc_data = LOCATIONS.get(location, LOCATIONS["锈带城"])
        char.description = f"{background} | {location} - {loc_data['description']}"

        # 应用天赋描述
        talent_descs = [TALENTS[t]["description"] for t in talents if t in TALENTS]
        char.talent_description = " | ".join(talent_descs)

        return char

    def get_summary(self) -> str:
        """获取角色摘要"""
        return (f"{self.background} @ {self.location}\n"
                f"天赋：{', '.join(self.talents)}\n"
                f"💰${self.money} 💪{self.stamina} 🧠{self.sanity} 🍖{self.hunger}\n"
                f"债务：${self.debt} | 自由指数：{self.freedom_index}")


def get_background_list() -> List[Tuple[str, str]]:
    """获取背景列表"""
    return [(k, v["description"]) for k, v in BACKGROUNDS.items()]


def get_location_list() -> List[Tuple[str, str, str]]:
    """获取地点列表"""
    return [(k, v["difficulty"], v["description"]) for k, v in LOCATIONS.items()]


def get_talent_list() -> List[Tuple[str, str]]:
    """获取天赋列表"""
    return [(k, v["description"]) for k, v in TALENTS.items()]
