from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import CreativeBrief, ScriptPackage


class ScriptProvider(ABC):
    @abstractmethod
    def generate(self, brief: CreativeBrief) -> ScriptPackage:
        raise NotImplementedError
