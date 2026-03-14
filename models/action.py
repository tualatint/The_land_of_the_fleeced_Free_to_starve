# -*- coding: utf-8 -*-
"""
行动定义模块
"""
from dataclasses import dataclass
from typing import Dict, List, Optional, Callable


@dataclass
class Action:
    """
    行动类

    Attributes:
        id: 行动 ID
        name: 行动名称
        description: 行动描述
        stamina_cost: 体力消耗
        sanity_cost: 精神消耗
        hunger_cost: 饥饿消耗
        money_min: 最小收益
        money_max: 最大收益
        risk: 风险类型 (None/crash/expose/chase/arrest/infection)
        risk_chance: 风险触发概率
        requirements: 前置条件 (技能/物品/身份)
        reward: 特殊奖励 (例如：has_fake_id)
        reward_amount: 奖励数量
    """
    id: str
    name: str
    description: str
    stamina_cost: int = 0
    sanity_cost: int = 0
    hunger_cost: int = 0
    money_min: int = 0
    money_max: int = 0
    risk: Optional[str] = None
    risk_chance: float = 0.0
    requirements: Dict[str, any] = None
    reward: Optional[str] = None
    reward_amount: Optional[int] = None


# ═══════════════════════════════════════════════════════════════
# 合法工作行动
# ═══════════════════════════════════════════════════════════════
LEGAL_JOBS = {
    "dishwasher": Action(
        id="dishwasher",
        name="刷盘子",
        description="餐馆后厨洗盘子",
        stamina_cost=15,
        sanity_cost=5,
        hunger_cost=10,
        money_min=60,
        money_max=100,
        requirements={"location": ["自由港", "锈带城"]},
    ),
    "delivery": Action(
        id="delivery",
        name="送外卖",
        description="骑电动车送餐",
        stamina_cost=20,
        sanity_cost=5,
        hunger_cost=15,
        money_min=80,
        money_max=150,
        risk="crash",
        risk_chance=0.15,
    ),
    "caregiver": Action(
        id="caregiver",
        name="护工",
        description="照顾老人/病人",
        stamina_cost=15,
        sanity_cost=15,
        hunger_cost=10,
        money_min=100,
        money_max=180,
        requirements={"skill": ["护工证"]},
    ),
    "farmhand": Action(
        id="farmhand",
        name="农场工",
        description="农场采摘/种植",
        stamina_cost=25,
        sanity_cost=5,
        hunger_cost=20,
        money_min=70,
        money_max=120,
        requirements={"location": ["边陲镇"]},
    ),
    "cleaner": Action(
        id="cleaner",
        name="保洁",
        description="办公室/住宅清洁",
        stamina_cost=15,
        sanity_cost=0,
        hunger_cost=10,
        money_min=50,
        money_max=90,
    ),
    "chef": Action(
        id="chef",
        name="厨师",
        description="后厨炒菜",
        stamina_cost=20,
        sanity_cost=5,
        hunger_cost=10,
        money_min=120,
        money_max=200,
        requirements={"skill": ["厨艺"]},
    ),
}

# ═══════════════════════════════════════════════════════════════
# 灰产行动
# ═══════════════════════════════════════════════════════════════
GRAY_JOBS = {
    "daigou": Action(
        id="daigou",
        name="代购",
        description="帮人带货/免税品倒卖",
        stamina_cost=10,
        sanity_cost=10,
        hunger_cost=5,
        money_min=200,
        money_max=500,
        risk="customs",
        risk_chance=0.25,
    ),
    "queue_stand": Action(
        id="queue_stand",
        name="占位排队",
        description="帮人排队拿号",
        stamina_cost=20,
        sanity_cost=5,
        hunger_cost=15,
        money_min=50,
        money_max=100,
        risk="gang",
        risk_chance=0.2,
    ),
    "brush_order": Action(
        id="brush_order",
        name="刷单",
        description="电商刷单赚佣金",
        stamina_cost=5,
        sanity_cost=10,
        hunger_cost=5,
        money_min=30,
        money_max=150,
        risk="ban",
        risk_chance=0.3,
    ),
}

# ═══════════════════════════════════════════════════════════════
# 犯罪行动
# ═══════════════════════════════════════════════════════════════
CRIME_JOBS = {
    "theft": Action(
        id="theft",
        name="盗窃",
        description="商店顺货/入室盗窃",
        stamina_cost=15,
        sanity_cost=25,
        hunger_cost=10,
        money_min=300,
        money_max=800,
        risk="arrest",
        risk_chance=0.3,
    ),
    "scam": Action(
        id="scam",
        name="诈骗",
        description="电话诈骗/网络诈骗",
        stamina_cost=10,
        sanity_cost=30,
        hunger_cost=5,
        money_min=500,
        money_max=1500,
        risk="arrest",
        risk_chance=0.25,
        requirements={"skill": ["键盘斗士"]},
    ),
    "cargo": Action(
        id="cargo",
        name="运货",
        description="帮人运送'特殊货物'",
        stamina_cost=20,
        sanity_cost=35,
        hunger_cost=15,
        money_min=1000,
        money_max=3000,
        risk="arrest",
        risk_chance=0.4,
    ),
}

# ═══════════════════════════════════════════════════════════════
# 生存行动
# ═══════════════════════════════════════════════════════════════
SURVIVAL_ACTIONS = {
    "beg": Action(
        id="beg",
        name="乞讨",
        description="街头要饭",
        stamina_cost=10,
        sanity_cost=15,
        hunger_cost=5,
        money_min=20,
        money_max=60,
        risk="chase",
        risk_chance=0.2,
    ),
    "rest": Action(
        id="rest",
        name="休息",
        description="在家睡觉恢复体力",
        stamina_cost=-25,
        sanity_cost=-10,
        hunger_cost=10,
        money_min=-30,
        money_max=-30,  # 生活费
    ),
    "eat": Action(
        id="eat",
        name="吃饭",
        description="填饱肚子",
        stamina_cost=0,
        sanity_cost=0,
        hunger_cost=-40,
        money_min=-50,
        money_max=-20,  # 餐费
    ),
    "hospital": Action(
        id="hospital",
        name="看病",
        description="地下诊所治疗",
        stamina_cost=0,
        sanity_cost=-10,
        hunger_cost=0,
        money_min=-300,
        money_max=-150,
        risk="infection",
        risk_chance=0.3,
    ),
}

# ═══════════════════════════════════════════════════════════════
# 网络行动
# ═══════════════════════════════════════════════════════════════
NETWORK_ACTIONS = {
    "stream_pity": Action(
        id="stream_pity",
        name="网络卖惨",
        description="直播/拍视频卖惨赚钱",
        stamina_cost=5,
        sanity_cost=15,
        hunger_cost=5,
        money_min=100,
        money_max=400,
        risk="expose",
        risk_chance=0.2,
    ),
    "forum_fight": Action(
        id="forum_fight",
        name="论坛对线",
        description="在论坛和水军辩论",
        stamina_cost=10,
        sanity_cost=-20,  # 恢复精神 (爽了)
        hunger_cost=5,
        money_min=0,
        money_max=0,
        reward="freedom_index",
        reward_amount=5,
    ),
    "crypto_shill": Action(
        id="crypto_shill",
        name="推销虚拟货币",
        description="向同胞推荐'自由币'",
        stamina_cost=5,
        sanity_cost=10,
        hunger_cost=5,
        money_min=200,
        money_max=1000,
        risk="reputation",
        risk_chance=0.4,
    ),
}

# ═══════════════════════════════════════════════════════════════
# 黑市行动
# ═══════════════════════════════════════════════════════════════
BLACK_MARKET_ACTIONS = {
    "fake_id": Action(
        id="fake_id",
        name="买假证",
        description="购买假身份证件",
        stamina_cost=0,
        sanity_cost=5,
        hunger_cost=0,
        money_min=-1500,
        money_max=-1500,
        reward="has_fake_id",
    ),
    "memory_erasure": Action(
        id="memory_erasure",
        name="记忆消除剂",
        description="重置精神值，但随机遗忘技能",
        stamina_cost=0,
        sanity_cost=-100,  # 完全恢复
        hunger_cost=10,
        money_min=-800,
        money_max=-800,
        risk="skill_loss",
        risk_chance=0.5,
    ),
    "army_ration": Action(
        id="army_ration",
        name="过期军粮",
        description="便宜但可能拉肚子",
        stamina_cost=0,
        sanity_cost=0,
        hunger_cost=-50,
        money_min=-50,
        money_max=-50,
        risk="sickness",
        risk_chance=0.3,
    ),
}


def get_all_actions() -> Dict[str, Action]:
    """获取所有行动"""
    all_actions = {}
    all_actions.update(LEGAL_JOBS)
    all_actions.update(GRAY_JOBS)
    all_actions.update(CRIME_JOBS)
    all_actions.update(SURVIVAL_ACTIONS)
    all_actions.update(NETWORK_ACTIONS)
    all_actions.update(BLACK_MARKET_ACTIONS)
    return all_actions


def get_actions_by_category(category: str) -> Dict[str, Action]:
    """按类别获取行动"""
    categories = {
        "legal": LEGAL_JOBS,
        "gray": GRAY_JOBS,
        "crime": CRIME_JOBS,
        "survival": SURVIVAL_ACTIONS,
        "network": NETWORK_ACTIONS,
        "black_market": BLACK_MARKET_ACTIONS,
    }
    return categories.get(category, {})
