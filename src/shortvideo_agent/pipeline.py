from __future__ import annotations

import json
from pathlib import Path

from .agent import CreativeAgent
from .audio import EdgeTTSSynthesizer, SilentAudioSynthesizer
from .models import CreativeBrief, RenderArtifacts
from .renderer import VideoRenderer


class ShortVideoPipeline:
    def __init__(self, provider: str = "mock", tts: str = "silent") -> None:
        self.agent = CreativeAgent(provider=provider)
        self.renderer = VideoRenderer()
        self.audio = self._build_audio(tts)

    def run(
        self,
        brief: CreativeBrief,
        output_dir: str | Path = "outputs",
        voice: str | None = None,
    ) -> RenderArtifacts:
        output_path = Path(output_dir) / self._safe_name(brief.idea)
        output_path.mkdir(parents=True, exist_ok=True)

        script = self.agent.generate_script(brief)
        script_path = output_path / "script.json"
        audio_ext = ".mp3" if self.audio.__class__.__name__ == "EdgeTTSSynthesizer" else ".wav"
        audio_path = output_path / f"voice{audio_ext}"
        video_path = output_path / "video.mp4"

        script_path.write_text(
            json.dumps(script.model_dump(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        self.audio.synthesize(script, audio_path, voice=voice)
        self.renderer.render(script, audio_path, video_path)
        return RenderArtifacts(
            output_dir=output_path,
            script_path=script_path,
            audio_path=audio_path,
            video_path=video_path,
        )

    def _build_audio(self, tts: str):
        if tts == "edge":
            return EdgeTTSSynthesizer()
        return SilentAudioSynthesizer()

    def _safe_name(self, name: str) -> str:
        cleaned = "".join(char if char.isalnum() else "_" for char in name.strip())
        return cleaned[:48].strip("_") or "short_video"
