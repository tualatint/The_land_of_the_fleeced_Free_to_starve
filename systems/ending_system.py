# -*- coding: utf-8 -*-
"""
结局系统模块
"""
from dataclasses import dataclass
from typing import Dict, List, Callable, Optional
from models.state import GameState


@dataclass
class Ending:
    """
    结局类

    Attributes:
        id: 结局 ID
        name: 结局名称
        trigger: 触发条件函数
        text: 结局文本
        ending_type: 类型 (bad/hidden/good)
        lecture: 说教文本
    """
    id: str
    name: str
    trigger: Callable[[GameState], bool]
    text: str
    ending_type: str = "bad"
    lecture: str = ""


# ═══════════════════════════════════════════════════════════════
# 结局定义
# ═══════════════════════════════════════════════════════════════
ENDINGS = [
    # ───────────────────────────────────────────────────────────
    # Bad Endings
    # ───────────────────────────────────────────────────────────
    Ending(
        id="starve",
        name="💀 饿死",
        trigger=lambda s: s.stamina <= 0 and s.money <= 0,
        ending_type="bad",
        lecture="这一切都是值得的，虽然你一无所有，但是你获得了自由。",
        text="""
        你蜷缩在法拉盛地铁站的通风口，
        最后闻到的是别人吃剩的汉堡味道。

        手机里还有妈妈发来的微信：
        "儿子，钱够不够？不够妈再打点过来"

        你没有回复。

        【BAD ENDING - 饿死街头】
        解锁成就：沉默的儿子
        """
    ),
    Ending(
        id="sick_death",
        name="💀 病死",
        trigger=lambda s: s.stamina <= 0 and s.money > 0,
        ending_type="bad",
        lecture="您工作了 18 小时获得：自由呼吸权 +1",
        text="""
        急诊室的护士问："有保险吗？"
        你掏出黑户证，没说话。

        "下一个！"

        你躺在等候室的椅子上，
        再也没能起来。

        钱包里有$3200，
        够买一张单程机票，
        或者一场像样的葬礼。

        【BAD ENDING - 病死异乡】
        解锁成就：有钱没命花
        """
    ),
    Ending(
        id="arrested",
        name="💀 入狱",
        trigger=lambda s: s.arrested,
        ending_type="bad",
        lecture="你证明了坚持的意义",
        text="""
        铁门"哐"的一声关上。

        你突然笑了——
        这是你三个月来第一次有地方住，
        一天两顿饭有着落。

        狱警问你："怎么了？"
        你说："终于到家了。"

        【BAD ENDING - 铁窗生涯】
        解锁成就：监狱是我家
        """
    ),
    Ending(
        id="deported",
        name="💀 遣返",
        trigger=lambda s: s.deported,
        ending_type="bad",
        lecture="下辈子记得选简单模式",
        text="""
        飞机降落浦东机场。

        你拖着行李箱，
        里面装着这三年的全部家当：
        几件衣服，一张照片，
        还有一张没兑现的工资条。

        海关问："去哪？"
        你说："回家。"

        只是不知道哪里才是家。

        【BAD ENDING - 遣返回国】
        解锁成就：落叶归根
        """
    ),
    Ending(
        id="mental_break",
        name="💀 精神崩溃",
        trigger=lambda s: s.sanity <= 0,
        ending_type="bad",
        lecture="自由从未缺席，只是你够不着",
        text="""
        你在 TikTok 上直播吃草。

        粉丝们打赏了$500，
        说这是"行为艺术"。

        他们不知道你是认真的。

        你看着屏幕里的自己，
        突然不认识那个人是谁了。

        【BAD ENDING - 精神崩溃】
        解锁成就：网红生涯
        """
    ),
    Ending(
        id="street_death",
        name="💀 街头枪杀",
        trigger=lambda s: s.stamina <= 10 and s.exposure >= 60,
        ending_type="bad",
        lecture="你的故事将成为后来人的笑话",
        text="""
        "把手举起来！"

        你听不懂英语，
        只是想伸手掏口袋里的面包。

        枪响了。

        新闻标题第二天是：
        "警方击毙可疑人员"

        没人知道你是谁。

        【BAD ENDING - 街头枪杀】
        解锁成就：无声死亡
        """
    ),
    Ending(
        id="suicide",
        name="💀 自杀",
        trigger=lambda s: s.sanity <= 20 and s.stamina <= 30 and s.money <= 200,
        ending_type="bad",
        lecture="别难过，至少你为 GDP 做出了贡献",
        text="""
        你站在天桥上，
        看着下面的车流。

        手机里传来老家房子的照片——
        那是你离开前卖掉的，
        现在属于别人了。

        你闭上眼，跳了下去。

        没有人在意。

        【BAD ENDING - 自我了结】
        解锁成就：无声告别
        """
    ),
    Ending(
        id="debt_death",
        name="💀 高利贷",
        trigger=lambda s: s.debt >= 50000 and s.day >= 20,
        ending_type="bad",
        lecture="恭喜！您的债务已超越父辈",
        text="""
        门被砸开时，
        你正在数最后几个硬币。

        "欠的十万，今天必须还。"

        你没有。

        第二天，
        你的手指少了一根。

        第三天，
        你消失了。

        【BAD ENDING - 人间蒸发】
        解锁成就：欠债还钱
        """
    ),
    Ending(
        id="overwork",
        name="💀 过劳死",
        trigger=lambda s: s.stamina <= 0 and s.day >= 15 and s.money >= 5000,
        ending_type="bad",
        lecture="你证明了韭菜也有春天",
        text="""
        你终于攒够了五万块。
        再打两个月工，
        就能寄回家盖房子了。

        但你倒在了厨房里，
        手里还拿着没洗完的盘子。

        尸检报告：
        连续工作 72 小时，
        心脏衰竭。

        【BAD ENDING - 过劳死】
        解锁成就：奋斗终生
        """
    ),
    Ending(
        id="hunger_death",
        name="💀 饿殍",
        trigger=lambda s: s.hunger >= 100,
        ending_type="bad",
        lecture="自由币价格今日上涨 300%，可惜你没赶上",
        text="""
        你的胃已经不再疼痛，
        因为它已经麻木了。

        最后的感觉是空虚，
        不是精神上的，
        是物理上的。

        【BAD ENDING - 饿殍】
        解锁成就：绝食抗议
        """
    ),
    # ───────────────────────────────────────────────────────────
    # Hidden Endings
    # ───────────────────────────────────────────────────────────
    Ending(
        id="influencer",
        name="🌟 网红",
        trigger=lambda s: s.money >= 5000 and s.sanity >= 80 and s.day >= 25,
        ending_type="hidden",
        lecture="你成为了自己讨厌的人",
        text="""
        你的 TikTok 账号有 100 万粉丝了。

        他们叫你"励志哥"，
        说你是"美国梦的化身"。

        品牌找你代言，
        媒体请你上节目。

        只是每晚你还要演——
        演那个曾经悲惨的自己。

        【HIDDEN ENDING - 网红人生】
        解锁成就：流量密码
        """
    ),
    Ending(
        id="green_card",
        name="🌟 绿卡",
        trigger=lambda s: s.identity == "绿卡待办" and s.day >= 28,
        ending_type="hidden",
        lecture="坚持就是胜利，虽然胜利也没什么用",
        text="""
        绿卡寄到了。

        你看着卡片上的照片，
        那是三年前的自己，
        眼神里还有光。

        现在的你，
        已经记不起那时的梦了。

        但你赢了。

        【HIDDEN ENDING - 绿卡到手】
        解锁成就：合法居民
        """
    ),
    Ending(
        id="awakening",
        name="🌟 觉醒",
        trigger=lambda s: len(s.hidden_clues) >= 3,
        ending_type="hidden",
        lecture="有时候，不知道才是幸福",
        text="""
        你拼凑起了所有的线索。

        所谓的"自由"，
        不过是一个精心设计的谎言。

        但你已经走得太远，
        回不了头了。

        你选择保持沉默，
        因为说出真相的代价，
        你比谁都清楚。

        【HIDDEN ENDING - 觉醒者】
        解锁成就：看透一切
        """
    ),
    # ───────────────────────────────────────────────────────────
    # Good Ending (唯一)
    # ───────────────────────────────────────────────────────────
    Ending(
        id="deportation",
        name="🎉 大驱逐",
        trigger=lambda s: s.day >= 30,
        ending_type="good",
        lecture="这一切都是值得的，虽然你一无所有，但是你获得了自由",
        text="""
        "懂王当选了！"

        电视里传来欢呼声。
        新总统宣布：
        "所有非法移民，全部驱逐！"

        你被请上了飞机，
        免费机票，还有工作人员"护送"。

        身后是哭喊的同胞，
        前面是未知的"回家"。

        你赢了。
        虽然不知道为什么。

        【GOOD ENDING - 被驱逐的胜利】
        解锁成就：懂王保佑
        """
    ),
    Ending(
        id="amnesty",
        name="🎉 大赦",
        trigger=lambda s: s.day >= 60 and s.crime_count == 0 and s.freedom_index >= 70,
        ending_type="good",
        lecture="你是个好人，虽然没什么用",
        text="""
        你等到了这一天。

        大赦法案通过了。
        像你这样"表现良好"的，
        可以申请合法身份。

        你填表，按手印，拍照。
        工作人员说："恭喜。"

        你看着窗外的雨，
        想起那些没能等到这一天的人。

        【GOOD ENDING - 大赦天下】
        解锁成就：天选之子
        """
    ),
]


class EndingSystem:
    """结局系统管理器"""

    def __init__(self):
        self.endings_by_type = {"bad": [], "hidden": [], "good": []}
        self._categorize_endings()

    def _categorize_endings(self):
        """将结局按类型分组"""
        for ending in ENDINGS:
            self.endings_by_type[ending.ending_type].append(ending)

    def check_ending(self, state: GameState) -> Optional[Ending]:
        """检查是否触发结局"""
        # 优先级：good > hidden > bad
        for ending_type in ["good", "hidden", "bad"]:
            for ending in self.endings_by_type[ending_type]:
                try:
                    if ending.trigger(state):
                        return ending
                except:
                    continue
        return None

    def get_lecture(self, ending: Ending) -> str:
        """获取说教文本"""
        if ending.lecture:
            return ending.lecture

        from config import DEATH_SLOGANS
        import random
        return random.choice(DEATH_SLOGANS)

    def get_all_ending_names(self) -> List[str]:
        """获取所有结局名称"""
        return [e.name for e in ENDINGS]
