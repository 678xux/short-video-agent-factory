from __future__ import annotations

from .models import CreativeBrief, ScriptPackage
from .providers import MockScriptProvider, ScriptProvider


class CreativeAgent:
    def __init__(self, provider: str = "mock") -> None:
        self.provider_name = provider
        self.provider = self._build_provider(provider)

    def generate_script(self, brief: CreativeBrief) -> ScriptPackage:
        return self.provider.generate(brief)

    def _build_provider(self, provider: str) -> ScriptProvider:
        if provider == "openai":
            from .providers.openai_provider import OpenAIScriptProvider

            return OpenAIScriptProvider()
        return MockScriptProvider()
