from __future__ import annotations

from .models import CreativeBrief


def build_script_prompt(brief: CreativeBrief) -> str:
    return f"""
你是一名擅长短视频增长的中文口播编导。请根据以下 brief 生成一份适合竖屏口播短视频的脚本。

要求：
1. 总时长控制在 {brief.duration} 秒左右。
2. 受众是：{brief.audience}
3. 平台是：{brief.platform}
4. 语气是：{brief.tone}
5. 开头 3 秒必须有强钩子。
6. 口播必须自然、口语化、信息密度高。
7. 输出 JSON，字段必须包含：
   - title
   - hook
   - persona
   - narration
   - call_to_action
   - hashtags
   - scenes
8. scenes 至少 4 段，每段包含：
   - index
   - start
   - end
   - headline
   - narration
   - visual
   - caption
   - keywords

创意方向：{brief.idea}
""".strip()
