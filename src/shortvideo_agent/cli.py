from __future__ import annotations

from pathlib import Path

import typer
from rich import print

from .models import CreativeBrief
from .pipeline import ShortVideoPipeline

app = typer.Typer(help="短视频自动生产 Coding Agent")


@app.callback()
def main() -> None:
    """CLI entrypoint."""


@app.command()
def make(
    idea: str = typer.Argument(..., help="创意方向"),
    audience: str = typer.Option("泛知识内容用户", help="目标受众"),
    platform: str = typer.Option("抖音", help="发布平台"),
    duration: int = typer.Option(45, help="视频时长，单位秒"),
    tone: str = typer.Option("专业、口语化、节奏快", help="口播语气"),
    provider: str = typer.Option("mock", help="脚本生成 provider: mock/openai"),
    tts: str = typer.Option("silent", help="配音方式: silent/edge"),
    voice: str = typer.Option(None, help="TTS 音色"),
    output_dir: Path = typer.Option("outputs", help="输出目录"),
) -> None:
    pipeline = ShortVideoPipeline(provider=provider, tts=tts)
    brief = CreativeBrief(
        idea=idea,
        audience=audience,
        platform=platform,
        duration=duration,
        tone=tone,
    )
    artifacts = pipeline.run(brief, output_dir=output_dir, voice=voice)
    print(f"[green]完成[/green] 视频输出目录: {artifacts.output_dir}")
    print(f"[cyan]脚本[/cyan]: {artifacts.script_path}")
    print(f"[cyan]音频[/cyan]: {artifacts.audio_path}")
    print(f"[cyan]视频[/cyan]: {artifacts.video_path}")


if __name__ == "__main__":
    app()
