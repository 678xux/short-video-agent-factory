from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field


class CreativeBrief(BaseModel):
    idea: str
    audience: str = "泛知识内容用户"
    platform: str = "抖音"
    duration: int = 45
    tone: str = "专业、口语化、节奏快"


class Scene(BaseModel):
    index: int
    start: float
    end: float
    headline: str
    narration: str
    visual: str
    caption: str
    keywords: list[str] = Field(default_factory=list)


class ScriptPackage(BaseModel):
    title: str
    hook: str
    persona: str
    narration: str
    call_to_action: str
    hashtags: list[str] = Field(default_factory=list)
    scenes: list[Scene] = Field(default_factory=list)

    @property
    def duration(self) -> float:
        if not self.scenes:
            return 0.0
        return self.scenes[-1].end


class RenderArtifacts(BaseModel):
    output_dir: Path
    script_path: Path
    audio_path: Path
    video_path: Path
