from shortvideo_agent.models import CreativeBrief
from shortvideo_agent.pipeline import ShortVideoPipeline


def test_pipeline_creates_expected_artifacts(tmp_path, monkeypatch):
    def fake_render(_self, _script, _audio_path, video_path):
        video_path.write_bytes(b"demo-video")
        return video_path

    monkeypatch.setattr("shortvideo_agent.pipeline.VideoRenderer.render", fake_render)
    pipeline = ShortVideoPipeline(provider="mock", tts="silent")
    artifacts = pipeline.run(
        CreativeBrief(idea="测试 AI 自动短视频", duration=8),
        output_dir=tmp_path,
    )
    assert artifacts.script_path.exists()
    assert artifacts.audio_path.exists()
    assert artifacts.video_path.exists()
