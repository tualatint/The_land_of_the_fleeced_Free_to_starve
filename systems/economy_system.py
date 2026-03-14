# -*- coding: utf-8 -*-
"""
经济系统模块
处理金钱、债务、交易等
"""
import random
from typing import List, Dict, Tuple, Optional
from models.state import GameState
from models.action import Action, get_all_actions
from config import ECONOMY_CONFIG


class EconomySystem:
    """经济系统管理器"""

    def __init__(self):
        self.actions = get_all_actions()

    def get_available_actions(self, state: GameState) -> List[Action]:
        """获取当前可用的行动"""
        available = []
        for action in self.actions.values():
            if self.can_perform_action(state, action):
                available.append(action)
        return available

    def can_perform_action(self, state: GameState, action: Action) -> bool:
        """检查是否可以执行某个行动"""
        # 检查体力
        if state.stamina + action.stamina_cost < 0:
            return False

        # 检查精神
        if state.sanity + action.sanity_cost < 0:
            return False

        # 检查金钱
        if state.money + action.money_min < 0:
            return False

        # 检查前置条件
        if action.requirements:
            for req_type, req_value in action.requirements.items():
                if req_type == "location" and state.location not in req_value:
                    return False
                if req_type == "skill" and req_value not in state.skills:
                    return False

        return True

    def perform_action(self, state: GameState, action_id: str) -> Tuple[bool, str, Dict]:
        """执行行动"""
        if action_id not in self.actions:
            return False, "无效行动", {}

        action = self.actions[action_id]
        if not self.can_perform_action(state, action):
            return False, "无法执行此行动", {}

        # 计算收益
        money_change = random.randint(action.money_min, action.money_max)
        stamina_change = action.stamina_cost
        sanity_change = action.sanity_cost
        hunger_change = action.hunger_cost

        # 降低犯罪风险（蛇头小弟天赋）
        if "老油条" in state.talents and "crime" in action_id:
            action.risk_chance *= 0.8

        # 厨师加成
        if "厨艺" in state.skills and action_id == "chef":
            money_change = int(money_change * 1.2)

        # 网络收益加成
        if "键盘斗士" in state.talents and action_id in ["stream_pity", "forum_fight"]:
            money_change = int(money_change * 1.3)

        # 更新状态
        state.money += money_change
        state.stamina += stamina_change
        state.sanity += sanity_change
        state.hunger += hunger_change
        state.total_earned += max(0, money_change)
        state.total_spent += abs(min(0, money_change))

        # 记录上一个行动
        state.last_action = action_id

        # 构建结果文本
        result = f"{action.name}: {'+' if money_change >= 0 else ''}${money_change}, "
        result += f"{'+' if stamina_change >= 0 else ''}{stamina_change}💪, "
        result += f"{'+' if sanity_change >= 0 else ''}{sanity_change}🧠, "
        result += f"{'+' if hunger_change >= 0 else ''}{hunger_change}🍖"

        # 风险判定
        risk_result = self.check_risk(state, action)
        if risk_result:
            result += f"\n⚠️ {risk_result}"

        # 处理效果
        effects = {}
        if action.reward:
            effects[action.reward] = action.reward_amount

        return True, result, effects

    def check_risk(self, state: GameState, action: Action) -> str:
        """检查行动风险"""
        if not action.risk or random.random() >= action.risk_chance:
            return ""

        if action.risk == "crash":  # 车祸
            state.stamina -= 20
            state.money -= 100
            return "发生车祸！受伤了"

        elif action.risk == "expose":  # 被举报
            state.exposure += 25
            state.sanity -= 10
            return "被人举报！曝光度上升"

        elif action.risk == "chase":  # 驱逐
            state.deported = True
            return "被警察驱赶！"

        elif action.risk == "arrest":  # 入狱
            state.arrested = True
            return "你被捕了！"

        elif action.risk == "infection":  # 感染
            state.stamina -= 15
            return "感染了疾病！"

        elif action.risk == "skill_loss":  # 技能丢失
            if state.skills:
                lost_skill = random.choice(state.skills)
                state.skills.remove(lost_skill)
                return f"忘记了技能：{lost_skill}"

        return ""

    def update_daily(self, state: GameState):
        """每日经济更新"""
        # 债务增长
        state.debt = int(state.debt * (1 + ECONOMY_CONFIG["debt_interest_rate"]))

        # 饥饿增长
        state.hunger += ECONOMY_CONFIG["hunger_growth_per_day"]

        # 饥饿影响
        if state.hunger > ECONOMY_CONFIG["hunger_damage_threshold"]:
            state.stamina -= (state.hunger - ECONOMY_CONFIG["hunger_damage_threshold"]) // 10

        # 曝光度自然衰减
        state.exposure = max(0, state.exposure - 2)

        # 连续工作天数重置
        if state.actions_left == 0:
            state.same_job_days += 1
        else:
            state.same_job_days = 0

    def get_talent_effects(self, state: GameState, talent_name: str) -> Dict:
        """获取天赋效果"""
        from models.character import TALENTS
        return TALENTS.get(talent_name, {}).get("effect", {})
