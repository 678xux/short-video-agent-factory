# 短视频自动生产 Coding Agent

基于 Coding Agent 的短视频自动生产 MVP：输入一个创意方向，系统自动生成口播文案、分镜、字幕、配音音频，并渲染成竖屏口播视频。

这个仓库面向“工程与 AI 结合能力”考察，重点展示如何把 LLM 生成能力、Agent 工作流、可插拔模型服务和本地视频工程串成一个可复用项目。

## 核心能力

- 创意输入：一句话描述主题、受众、平台、时长和语气。
- Agent 编排：自动拆解为选题定位、脚本结构、口播正文、分镜字幕和视频渲染任务。
- 可插拔 AI：默认 `mock` provider 可离线跑通；配置 OpenAI 后可切换真实大模型生成。
- 可插拔配音：默认生成静音音轨用于本地调试；可切换 `edge-tts` 生成中文口播音频。
- 视频输出：使用 Pillow + MoviePy 渲染 1080x1920 竖屏视频，包含标题、场景字幕和口播文案。
- 工程化交付：包含 CLI、配置样例、设计文档、测试和 GitHub Actions。

## 快速开始

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -e ".[dev]"
```

生成一个 demo 视频：

```bash
python -m shortvideo_agent make "AI 如何帮助普通人提升工作效率" --audience "职场新人" --duration 45 --tts silent
```

输出目录默认为 `outputs/`，会生成：

- `script.json`：完整脚本包，包含标题、人设、hook、分镜、字幕、话题标签。
- `voice.wav`：口播音频。默认 `silent` 是静音占位音轨。
- `video.mp4`：竖屏口播视频。

如需真实中文配音：

```bash
pip install edge-tts
python -m shortvideo_agent make "三分钟讲清楚 AI Agent" --tts edge --voice zh-CN-XiaoxiaoNeural
```

如果要启用真实 LLM：

```bash
copy .env.example .env
# 填入 OPENAI_API_KEY
pip install -e ".[openai]"
python -m shortvideo_agent make "用 AI 做短视频矩阵号" --provider openai
```

## 方案概览

```mermaid
flowchart LR
    A["创意方向"] --> B["CreativeAgent"]
    B --> C["脚本生成 Provider"]
    C --> D["ScriptPackage"]
    D --> E["TTS Provider"]
    D --> F["VideoRenderer"]
    E --> F
    F --> G["完整口播视频"]
```

完整方案见 [docs/方案设计.md](docs/方案设计.md)。

## 项目结构

```text
.
├── docs/
│   └── 方案设计.md
├── src/shortvideo_agent/
│   ├── agent.py
│   ├── audio.py
│   ├── cli.py
│   ├── models.py
│   ├── pipeline.py
│   ├── prompts.py
│   ├── renderer.py
│   └── providers/
├── tests/
├── pyproject.toml
└── README.md
```

## 技术选型

- Python 3.11+
- Typer：命令行入口
- OpenAI SDK：真实 LLM provider，可选
- edge-tts：真实中文 TTS provider，可选
- Pillow：视频帧绘制
- MoviePy：视频合成与音频绑定
- pytest：测试

## 后续可扩展方向

- 接入数字人口型驱动或 HeyGen/D-ID/LivePortrait 等 Avatar provider。
- 接入素材检索：Pexels、Unsplash、站内素材库或本地素材 RAG。
- 加入热点选题 Agent、A/B 版本脚本生成和自动评分。
- 增加 Web UI：输入创意，预览脚本，一键生成视频。
- 加入任务队列和批量生产能力，支持矩阵号生产。
