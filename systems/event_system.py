# -*- coding: utf-8 -*-
"""
事件系统模块

采用 EU4/CK2 风格的 MTTH (Mean Time To Happen) 机制
"""
import random
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional, Callable
from models.state import GameState


@dataclass
class EventOutcome:
    """事件结果"""
    description: str
    effects: Dict[str, int]
    probability: float


@dataclass
class Event:
    """
    事件类

    Attributes:
        id: 事件 ID
        name: 事件名称
        description: 事件描述
        mtth: 平均触发时间 (天)
        weight: 权重 (多事件竞争时)
        trigger: 触发条件函数
        outcomes: 可能的结果列表
        category: 事件类别
    """
    id: str
    name: str
    description: str
    mtth: int = 30
    weight: int = 50
    trigger: Optional[Callable] = None
    outcomes: List[Tuple[float, str, Dict[str, int]]] = None
    category: str = "normal"
    is_black_swan: bool = False


# ═══════════════════════════════════════════════════════════════
# 事件库
# ═══════════════════════════════════════════════════════════════
EVENTS = [
    # ───────────────────────────────────────────────────────────
    # 生存事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="landlord_raise_rent",
        name="💰 房东涨租",
        description="房东通知：下个月起每月涨租 $200",
        mtth=12,
        weight=90,
        trigger=lambda s: s.day >= 5,
        outcomes=[
            (1.0, "你只能咬牙接受", {"money": -200}),
        ],
        category="survival",
    ),
    Event(
        id="landlord_evict",
        name="💸 房东驱赶",
        description="房东发现你没钱交租，要把你赶出去...",
        mtth=10,
        weight=80,
        trigger=lambda s: s.day >= 10 and s.money < 500,
        outcomes=[
            (0.5, "你求情，暂时留下来了", {"money": -100, "sanity": -20}),
            (0.5, "你被赶到街上", {"stamina": -10, "sanity": -30}),
        ],
        category="survival",
    ),
    Event(
        id="get_sick",
        name="🤒 生病",
        description="你发烧了，需要看医生...",
        mtth=10,
        weight=80,
        trigger=lambda s: s.stamina < 60,
        outcomes=[
            (0.5, "你去了诊所，花了一笔钱", {"money": -400, "stamina": 20}),
            (0.5, "你硬扛过去了", {"stamina": -15, "sanity": -10}),
        ],
        category="survival",
    ),
    Event(
        id="emergency_room",
        name="🚑 急救",
        description="你晕倒了，被送进急诊室...",
        mtth=5,
        weight=100,
        trigger=lambda s: s.stamina < 30,
        outcomes=[
            (0.3, "有人帮你付了医药费", {"stamina": 30, "sanity": 10}),
            (0.7, "你欠下巨额医疗费", {"stamina": 20, "money": -2000}),
        ],
        category="survival",
        is_black_swan=True,
    ),
    Event(
        id="street_check",
        name="👮 街头临检",
        description="警察拦住你，要求出示证件...",
        mtth=15,
        weight=70,
        trigger=lambda s: s.identity == "黑户" and s.day >= 8,
        outcomes=[
            (0.3, "你逃跑，摔伤了", {"stamina": -20, "sanity": -20, "exposure": 30}),
            (0.4, "你被盘问后放行", {"sanity": -25}),
            (0.3, "你递上假证件，蒙混过关", {"sanity": -15}),
        ],
        category="survival",
    ),
    # ───────────────────────────────────────────────────────────
    # 社会事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="church_help",
        name="🍀 同胞互助",
        description="华人教会给你送来食物和物资",
        mtth=20,
        weight=50,
        outcomes=[
            (1.0, "你感激地收下", {"money": 150, "sanity": 10}),
        ],
        category="social",
    ),
    Event(
        id="friend_treat",
        name="🥟 老乡请客",
        description="开餐馆的老乡请你吃了顿饱饭...",
        mtth=25,
        weight=40,
        trigger=lambda s: s.money < 300,
        outcomes=[
            (1.0, "你吃得很感动", {"stamina": 10, "sanity": 15}),
        ],
        category="social",
    ),
    Event(
        id="racism",
        name="💀 种族歧视",
        description="有人对你大喊'滚回中国去！'",
        mtth=12,
        weight=60,
        trigger=lambda s: s.day >= 5,
        outcomes=[
            (0.5, "你默默走开", {"sanity": -15}),
            (0.5, "你和对方争执，差点动手", {"sanity": -25, "stamina": -5}),
        ],
        category="social",
    ),
    Event(
        id="robbery",
        name="👊 被抢劫",
        description="深夜回家路上，你被几个年轻人围住...",
        mtth=20,
        weight=50,
        trigger=lambda s: s.day >= 10 and s.identity == "黑户",
        outcomes=[
            (0.4, "你交出钱包，他们放你走了", {"money": -300, "sanity": -30}),
            (0.3, "你反抗，被打伤了", {"stamina": -30, "money": -200}),
            (0.3, "你大声呼救，他们跑了", {"sanity": -25}),
        ],
        category="social",
    ),
    # ───────────────────────────────────────────────────────────
    # 政治事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="trump_speech",
        name="📺 川普发言",
        description="川普在集会上说：'我们要把非法移民全部送走！'",
        mtth=8,
        weight=60,
        trigger=lambda s: s.day >= 10,
        outcomes=[
            (0.7, "你感到一阵恐慌", {"sanity": -20}),
            (0.3, "你冷笑：'反正也没什么可失去的'", {"sanity": 5}),
        ],
        category="political",
    ),
    Event(
        id="policy_rumor",
        name="📰 政策传闻",
        description="微信群里疯传：'明天开始大赦！'",
        mtth=10,
        weight=50,
        trigger=lambda s: s.day >= 15,
        outcomes=[
            (0.5, "你信了，结果是谣言", {"sanity": -15}),
            (0.5, "你没信，结果是真的", {"sanity": -20, "exposure": 20}),
        ],
        category="political",
    ),
    Event(
        id="election_debate",
        name="🗳️ 大选辩论",
        description="电视直播大选辩论，移民是焦点话题...",
        mtth=8,
        weight=50,
        trigger=lambda s: s.day >= 20,
        outcomes=[
            (0.5, "候选人说'要严打非法移民'", {"sanity": -25}),
            (0.5, "候选人说'要给移民机会'", {"sanity": 10}),
        ],
        category="political",
    ),
    # ───────────────────────────────────────────────────────────
    # 工作事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="boss_runaway",
        name="💰 老板跑路",
        description="餐馆老板突然关门跑路，欠你三个月工资...",
        mtth=15,
        weight=40,
        trigger=lambda s: s.day >= 12,
        outcomes=[
            (1.0, "你站在门口，手里拿着欠条", {"money": -1500, "sanity": -40}),
        ],
        category="work",
        is_black_swan=True,
    ),
    Event(
        id="labor_dispute",
        name="⚖️ 劳工纠纷",
        description="你被诬告偷窃，老板要报警...",
        mtth=20,
        weight=30,
        trigger=lambda s: s.day >= 15 and s.money < 1000,
        outcomes=[
            (0.5, "你赔钱了事", {"money": -500}),
            (0.5, "你被搜身，证明清白", {"sanity": -30, "stamina": -5}),
        ],
        category="work",
    ),
    Event(
        id="influencer_opportunity",
        name="📱 网红机会",
        description="有人建议你直播卖惨，说能赚钱...",
        mtth=25,
        weight=40,
        trigger=lambda s: s.sanity < 60,
        outcomes=[
            (0.6, "你试了，赚了些钱", {"money": 200, "sanity": -15}),
            (0.4, "你被网友骂惨了", {"sanity": -25, "money": 50}),
        ],
        category="work",
    ),
    # ───────────────────────────────────────────────────────────
    # 特殊角色事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="pregnant_checkup",
        name="🏥 孕妇产检",
        description="产检日到了，你需要去医院...",
        mtth=8,
        weight=100,
        trigger=lambda s: "孕妇" in s.character_name and s.day >= 15,
        outcomes=[
            (0.7, "一切正常，但花了一笔钱", {"money": -500, "sanity": 10}),
            (0.3, "发现并发症", {"stamina": -20, "money": -800, "sanity": -20}),
        ],
        category="special",
    ),
    Event(
        id="pregnant_birth",
        name="👶 孕妇生产",
        description="你顺利生产，孩子自动获得公民身份...",
        mtth=5,
        weight=100,
        trigger=lambda s: "孕妇" in s.character_name and s.day >= 20,
        outcomes=[
            (1.0, "你终于有了留下的理由", {"identity": "绿卡待办", "sanity": 30, "stamina": -20}),
        ],
        category="special",
    ),
    Event(
        id="smuggler_mission",
        name="🔪 蛇头任务",
        description="老大让你去接一批新偷渡客...",
        mtth=12,
        weight=80,
        trigger=lambda s: "蛇头" in s.character_name and s.day >= 10,
        outcomes=[
            (0.5, "任务成功，赚了$1000", {"money": 1000, "sanity": -20}),
            (0.5, "被警察发现，你跑了", {"sanity": -30, "exposure": 40}),
        ],
        category="special",
    ),
    # ───────────────────────────────────────────────────────────
    # 经济事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="casino",
        name="🎰 赌场运气",
        description="老乡带你去地下赌场...",
        mtth=18,
        weight=40,
        trigger=lambda s: s.money > 1500 and s.day >= 8,
        outcomes=[
            (0.3, "你赢了$500", {"money": 500}),
            (0.7, "你输了$800", {"money": -800, "sanity": -20}),
        ],
        category="economy",
    ),
    Event(
        id="inflation",
        name="📉 通货膨胀",
        description="物价飞涨，同样的钱买不到那么多东西了...",
        mtth=15,
        weight=50,
        trigger=lambda s: s.day >= 18,
        outcomes=[
            (1.0, "你勒紧裤腰带过日子", {"money": -300}),
        ],
        category="economy",
    ),
    Event(
        id="welfare_check",
        name="💵 福利支票",
        description="政府福利支票终于寄到了...",
        mtth=10,
        weight=60,
        trigger=lambda s: s.character_name == "孕妇🤰" and s.day >= 25,
        outcomes=[
            (1.0, "$800 的支票，够撑一阵了", {"money": 800, "sanity": 20}),
        ],
        category="economy",
    ),
    # ───────────────────────────────────────────────────────────
    # 危机事件
    # ───────────────────────────────────────────────────────────
    Event(
        id="pandemic",
        name="🦠 疫情封锁",
        description="疫情爆发，全城封锁！",
        mtth=6,
        weight=90,
        trigger=lambda s: s.day >= 10 and s.day <= 20,
        outcomes=[
            (1.0, "你无法工作，只能消耗积蓄", {"money": -600, "sanity": -20}),
        ],
        category="crisis",
        is_black_swan=True,
    ),
    Event(
        id="cold_wave",
        name="❄️ 寒流来袭",
        description="异常寒流，街头温度零下 20 度...",
        mtth=12,
        weight=60,
        trigger=lambda s: s.day >= 15 and s.stamina < 70,
        outcomes=[
            (0.5, "你找到避难所", {"stamina": 5, "sanity": 5}),
            (0.5, "你冻伤在街头", {"stamina": -25}),
        ],
        category="crisis",
    ),
    Event(
        id="restaurant_raid",
        name="🔥 黑店被查",
        description="你打黑工的餐馆被查处...",
        mtth=15,
        weight=50,
        trigger=lambda s: s.day >= 20,
        outcomes=[
            (0.5, "你及时跑了", {"sanity": -30, "exposure": 30}),
            (0.5, "你被抓到，罚款放出", {"money": -1000, "sanity": -40}),
        ],
        category="crisis",
    ),
    Event(
        id="mass_raid",
        name="🚨 大搜查",
        description="全城大搜查，抓捕非法移民...",
        mtth=10,
        weight=80,
        trigger=lambda s: s.day >= 22 and s.exposure > 40,
        outcomes=[
            (0.4, "你躲过一劫", {"sanity": -40, "exposure": 20}),
            (0.6, "你被带走", {"deported": True}),
        ],
        category="crisis",
        is_black_swan=True,
    ),
    # ───────────────────────────────────────────────────────────
    # 说教事件 (死亡时触发)
    # ───────────────────────────────────────────────────────────
    Event(
        id="death_lecture",
        name="🎓 自由的说教",
        description="",
        mtth=1,
        weight=100,
        outcomes=[
            (1.0, "这一切都是值得的，虽然你一无所有，但是你获得了自由", {}),
        ],
        category="lecture",
    ),
]


class EventSystem:
    """事件系统管理器"""

    def __init__(self):
        self.events_by_category = {}
        self.black_swan_queue = []
        self.consecutive_negative = 0
        self._categorize_events()

    def _categorize_events(self):
        """将事件按类别分组"""
        for event in EVENTS:
            if event.category not in self.events_by_category:
                self.events_by_category[event.category] = []
            self.events_by_category[event.category].append(event)

    def check_trigger(self, event: Event, state: GameState) -> bool:
        """检查事件是否满足触发条件"""
        if event.trigger is None:
            return True
        try:
            return event.trigger(state)
        except:
            return False

    def roll_mtth(self, event: Event, state: GameState) -> bool:
        """MTTH 判定"""
        # 根据难度阶段调整概率
        phase = state.get_phase()
        modifiers = {"phase1": 1.0, "phase2": 1.3, "phase3": 1.5}
        modifier = modifiers.get(phase, 1.0)

        # 自由指数影响
        freedom_mod = (100 - state.freedom_index) / 100

        adjusted_mtth = int(event.mtth * modifier * freedom_mod)
        return random.randint(1, max(1, adjusted_mtth)) == 1

    def resolve_event(self, event: Event) -> Tuple[str, Dict[str, int]]:
        """解析事件结果"""
        rand = random.random()
        cumulative = 0

        for prob, description, effects in event.outcomes:
            cumulative += prob
            if rand <= cumulative:
                return description, effects

        # 默认第一个结果
        return event.outcomes[0][1], event.outcomes[0][2]

    def get_death_lecture(self) -> str:
        """获取死亡说教文本"""
        from config import DEATH_SLOGANS
        return random.choice(DEATH_SLOGANS)

    def check_black_swan(self, state: GameState) -> List[Event]:
        """检查黑天鹅事件链"""
        # 连续 3 次负面事件后触发特殊剧情
        if self.consecutive_negative >= 3:
            self.consecutive_negative = 0
            black_swan_events = [e for e in EVENTS if e.is_black_swan]
            return random.sample(black_swan_events, min(2, len(black_swan_events)))
        return []

    def process_events(self, state: GameState) -> List[Tuple[Event, str, Dict]]:
        """
        处理当日事件
        返回：[(事件，结果描述，效果字典)]
        """
        results = []

        for event in EVENTS:
            # 检查是否已触发
            if event.name in state.events_triggered:
                continue

            # 检查触发条件
            if not self.check_trigger(event, state):
                continue

            # MTTH 判定
            if not self.roll_mtth(event, state):
                continue

            # 触发事件
            state.events_triggered.append(event.name)
            description, effects = self.resolve_event(event)

            # 追踪负面事件
            if any(v < 0 for v in effects.values()):
                self.consecutive_negative += 1
            else:
                self.consecutive_negative = 0

            results.append((event, description, effects))

        # 检查黑天鹅事件链
        black_swan_events = self.check_black_swan(state)
        for event in black_swan_events:
            if event.name not in state.events_triggered:
                state.events_triggered.append(event.name)
                description, effects = self.resolve_event(event)
                results.append((event, description, effects))

        return results
