# -*- coding: utf-8 -*-
"""
游戏状态模块
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class GameState:
    """
    游戏核心状态类

    生存指标:
    - stamina: 体力值 (0-100), 工作/犯罪消耗，归零无法行动
    - sanity: 精神值 (0-100), 遭遇事件消耗，归零精神崩溃
    - hunger: 饥饿值 (0-100), 随时间增长，>80 开始扣体力

    隐藏指标:
    - debt: 债务 (渡海费用), 每日 5% 利息，过高触发讨债
    - freedom_index: 自由指数 (0-100), 影响事件概率
    - united_front_value: 统战价值 (0-100), 决定特殊救援
    """

    # 基础状态
    character_name: str = ""
    background: str = ""  # 前程序员/教师/小店主/厨师/农民
    location: str = ""    # 自由港/锈带城/边陲镇
    talents: List[str] = field(default_factory=list)

    # 生存指标
    stamina: int = 80     # 体力
    sanity: int = 60      # 精神
    hunger: int = 0       # 饥饿

    # 资源
    money: int = 0
    debt: int = 10000     # 初始债务
    freedom_index: int = 50  # 自由指数

    # 隐藏值
    united_front_value: int = 30  # 统战价值 (隐藏)
    exposure: int = 0     # 曝光度
    crime_count: int = 0  # 犯罪次数

    # 身份状态
    identity: str = "黑户"  # 黑户/临时工/合法
    has_fake_id: bool = False
    employment: str = "无业"

    # 追踪
    last_action: str = ""  # 上一个行动

    # 进度
    day: int = 1
    actions_left: int = 3
    total_actions: int = 0

    # 游戏状态标志
    arrested: bool = False
    deported: bool = False
    hospitalized: bool = False
    game_over: bool = False

    # 追踪
    events_triggered: List[str] = field(default_factory=list)
    achievements_unlocked: List[str] = field(default_factory=list)
    consecutive_work_days: int = 0  # 连续工作天数
    same_job_days: int = 0  # 同一工作天数

    # 统计
    max_money: int = 0
    days_survived: int = 0
    total_earned: int = 0
    total_spent: int = 0

    # 隐藏线索 (觉醒结局需要)
    hidden_clues: List[str] = field(default_factory=list)

    # 技能/物品
    skills: List[str] = field(default_factory=list)
    items: List[str] = field(default_factory=list)

    def clamp(self):
        """限制所有值在合法范围内"""
        self.stamina = max(0, min(100, self.stamina))
        self.sanity = max(0, min(100, self.sanity))
        self.hunger = max(0, min(100, self.hunger))
        self.freedom_index = max(0, min(100, self.freedom_index))
        self.united_front_value = max(0, min(100, self.united_front_value))
        self.exposure = max(0, min(100, self.exposure))
        self.money = max(0, self.money)
        self.debt = max(0, self.debt)

        # 更新最大值
        if self.money > self.max_money:
            self.max_money = self.money

    def is_alive(self) -> bool:
        """检查是否存活"""
        if self.stamina <= 0:
            return False
        if self.sanity <= 0:
            return False
        if self.hunger >= 100:
            return False
        return True

    def get_phase(self) -> str:
        """获取当前难度阶段"""
        if self.day <= 15:
            return "phase1"
        elif self.day <= 30:
            return "phase2"
        else:
            return "phase3"

    def get_phase_name(self) -> str:
        """获取阶段名称"""
        phases = {
            "phase1": "适应期",
            "phase2": "压力期",
            "phase3": "绝望期"
        }
        return phases.get(self.get_phase(), "未知")

    def add_clue(self, clue: str):
        """添加隐藏线索"""
        if clue not in self.hidden_clues:
            self.hidden_clues.append(clue)

    def add_item(self, item: str):
        """添加物品"""
        if item not in self.items:
            self.items.append(item)

    def add_skill(self, skill: str):
        """添加技能"""
        if skill not in self.skills:
            self.skills.append(skill)
