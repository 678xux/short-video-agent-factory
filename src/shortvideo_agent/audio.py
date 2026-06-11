from __future__ import annotations

import asyncio
import wave
from abc import ABC, abstractmethod
from pathlib import Path

from .models import ScriptPackage


class AudioSynthesizer(ABC):
    @abstractmethod
    def synthesize(
        self,
        script: ScriptPackage,
        output_path: Path,
        voice: str | None = None,
    ) -> Path:
        raise NotImplementedError


class SilentAudioSynthesizer(AudioSynthesizer):
    sample_rate = 22050

    def synthesize(
        self,
        script: ScriptPackage,
        output_path: Path,
        voice: str | None = None,
    ) -> Path:
        duration_seconds = max(1, int(script.duration))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(output_path), "w") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(self.sample_rate)
            wav_file.writeframes(b"\x00\x00" * self.sample_rate * duration_seconds)
        return output_path


class EdgeTTSSynthesizer(AudioSynthesizer):
    def synthesize(
        self,
        script: ScriptPackage,
        output_path: Path,
        voice: str | None = None,
    ) -> Path:
        return asyncio.run(self._synthesize_async(script, output_path, voice))

    async def _synthesize_async(
        self, script: ScriptPackage, output_path: Path, voice: str | None = None
    ) -> Path:
        try:
            import edge_tts
        except ImportError as exc:
            raise RuntimeError("edge-tts 未安装，请先执行: pip install edge-tts") from exc

        output_path.parent.mkdir(parents=True, exist_ok=True)
        communicator = edge_tts.Communicate(
            script.narration,
            voice=voice or "zh-CN-XiaoxiaoNeural",
        )
        await communicator.save(str(output_path))
        return output_path
