from __future__ import annotations

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from ..models import CreativeBrief, ScriptPackage
from ..prompts import build_script_prompt
from .base import ScriptProvider


class OpenAIScriptProvider(ScriptProvider):
    def __init__(self, model: str | None = None) -> None:
        load_dotenv()
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate(self, brief: CreativeBrief) -> ScriptPackage:
        prompt = build_script_prompt(brief)
        response = self.client.responses.create(
            model=self.model,
            input=prompt,
            text={"format": {"type": "json_object"}},
        )
        content = response.output_text
        data = json.loads(content)
        return ScriptPackage.model_validate(data)
