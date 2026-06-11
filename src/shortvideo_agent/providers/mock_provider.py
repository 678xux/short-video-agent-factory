from __future__ import annotations

from ..models import CreativeBrief, Scene, ScriptPackage
from .base import ScriptProvider


class MockScriptProvider(ScriptProvider):
    def generate(self, brief: CreativeBrief) -> ScriptPackage:
        title = f"{brief.idea}：普通人也能马上上手的 3 个方法"
        duration = max(12, brief.duration)
        points = [
            0.0,
            duration * 0.18,
            duration * 0.4,
            duration * 0.65,
            duration * 0.86,
            float(duration),
        ]
        scenes = [
            Scene(
                index=1,
                start=points[0],
                end=points[1],
                headline="先抛结论",
                narration=(
                    f"如果你还觉得 {brief.idea} 离自己很远，那你已经慢了。"
                    "现在真正厉害的人，早就开始把它变成日常效率工具了。"
                ),
                visual="深色背景上出现大标题和结论句，制造强钩子。",
                caption=f"别再把 {brief.idea} 当成高门槛技术",
                keywords=["钩子", "反常识", "效率"],
            ),
            Scene(
                index=2,
                start=points[1],
                end=points[2],
                headline="第一种用法",
                narration=(
                    "第一，用它帮你整理信息。无论是会议纪要、资料总结，"
                    "还是复杂问题拆解，先让 AI 帮你搭骨架，你再做判断。"
                ),
                visual="屏幕中展示笔记、清单和整理后的结构化内容。",
                caption="先让 AI 整理，再由你决策",
                keywords=["整理", "总结", "结构化"],
            ),
            Scene(
                index=3,
                start=points[2],
                end=points[3],
                headline="第二种用法",
                narration="第二，用它帮你写初稿。文案、邮件、方案、脚本都不用从零开始。你最值钱的，不是打字速度，而是判断什么内容值得留下。",
                visual="稿纸和编辑界面切换，突出从空白到初稿的变化。",
                caption="别从零开始，先拿到第一版",
                keywords=["写作", "初稿", "提效"],
            ),
            Scene(
                index=4,
                start=points[3],
                end=points[4],
                headline="第三种用法",
                narration="第三，用它帮你复盘。把你今天做过的事、踩过的坑丢进去，让它帮你提炼规律，你会比单纯埋头做事成长得更快。",
                visual="时间线和复盘关键词逐步浮现。",
                caption="AI 最值钱的地方，是帮你复盘升级",
                keywords=["复盘", "成长", "规律"],
            ),
            Scene(
                index=5,
                start=points[4],
                end=points[5],
                headline="结尾号召",
                narration=(
                    "所以别再问 AI 有没有用，先问你有没有把它接进自己的工作流。"
                    "想要我继续拆解具体工具和玩法，评论区告诉我。"
                ),
                visual="结尾 CTA，按钮和评论互动提示出现。",
                caption="关键不是知道，而是接进工作流",
                keywords=["CTA", "评论", "转化"],
            ),
        ]
        narration = "".join(scene.narration for scene in scenes)
        return ScriptPackage(
            title=title,
            hook=scenes[0].narration,
            persona=f"面向{brief.audience}的 AI 效率教练",
            narration=narration,
            call_to_action="想看下一期具体工具清单，评论区留言。",
            hashtags=["#AI", "#效率提升", "#短视频自动生产", "#Agent"],
            scenes=scenes,
        )
