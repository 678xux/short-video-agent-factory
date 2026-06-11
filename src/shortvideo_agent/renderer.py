from __future__ import annotations

from pathlib import Path

import numpy as np
from moviepy import AudioFileClip, CompositeVideoClip, ImageClip
from PIL import Image, ImageDraw, ImageFont

from .models import Scene, ScriptPackage


class VideoRenderer:
    width = 1080
    height = 1920
    background_colors = [
        (20, 24, 82),
        (67, 32, 120),
        (12, 84, 96),
        (85, 41, 32),
        (38, 70, 36),
    ]

    def render(self, script: ScriptPackage, audio_path: Path, video_path: Path) -> Path:
        video_path.parent.mkdir(parents=True, exist_ok=True)
        clips = [self._scene_clip(scene) for scene in script.scenes]
        video = CompositeVideoClip(clips, size=(self.width, self.height))
        if audio_path.exists():
            video = video.with_audio(AudioFileClip(str(audio_path)))
        video.write_videofile(
            str(video_path),
            fps=24,
            codec="libx264",
            audio_codec="aac",
            logger=None,
        )
        return video_path

    def _scene_clip(self, scene: Scene) -> ImageClip:
        image = self._draw_scene(scene)
        array = np.array(image)
        duration = max(0.8, scene.end - scene.start)
        return ImageClip(array).with_start(scene.start).with_duration(duration)

    def _draw_scene(self, scene: Scene) -> Image.Image:
        color = self.background_colors[(scene.index - 1) % len(self.background_colors)]
        image = Image.new("RGB", (self.width, self.height), color)
        draw = ImageDraw.Draw(image)
        title_font = self._font(78)
        body_font = self._font(46)
        caption_font = self._font(54)
        small_font = self._font(34)

        draw.rounded_rectangle((72, 96, 1008, 270), radius=28, fill=(255, 255, 255, 28))
        draw.text((108, 126), f"Scene {scene.index}", font=small_font, fill=(240, 240, 240))
        draw.multiline_text(
            (108, 172),
            scene.headline,
            font=title_font,
            fill=(255, 255, 255),
            spacing=10,
        )

        draw.rounded_rectangle((72, 380, 1008, 1150), radius=32, fill=(255, 255, 255))
        narration_text = self._wrap_text(scene.narration, 16)
        draw.multiline_text(
            (118, 456),
            narration_text,
            font=body_font,
            fill=(20, 20, 20),
            spacing=18,
        )

        draw.rounded_rectangle((72, 1240, 1008, 1490), radius=28, fill=(250, 222, 82))
        draw.multiline_text(
            (108, 1310),
            self._wrap_text(scene.caption, 18),
            font=caption_font,
            fill=(35, 35, 35),
            spacing=14,
        )

        draw.multiline_text(
            (108, 1600),
            f"Visual Hint\n{self._wrap_text(scene.visual, 22)}",
            font=small_font,
            fill=(238, 238, 238),
            spacing=14,
        )
        return image

    def _font(self, size: int) -> ImageFont.ImageFont:
        candidates = [
            "C:/Windows/Fonts/msyh.ttc",
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/arial.ttf",
        ]
        for candidate in candidates:
            path = Path(candidate)
            if path.exists():
                return ImageFont.truetype(str(path), size=size)
        return ImageFont.load_default()

    def _wrap_text(self, text: str, chunk_size: int) -> str:
        lines = []
        current = []
        count = 0
        for char in text:
            current.append(char)
            count += 1
            if count >= chunk_size and char in "，。！？；,.!?; ":
                lines.append("".join(current).strip())
                current = []
                count = 0
        if current:
            lines.append("".join(current).strip())
        return "\n".join(lines)
