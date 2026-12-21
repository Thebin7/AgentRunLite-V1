"""Minimal tool contract used in week 01."""

from abc import ABC, abstractmethod
from enum import Enum
from typing import Any, ClassVar

from pydantic import BaseModel


class ToolSideEffect(str, Enum):
    READ_ONLY = "read_only"
    WRITE = "write"


class BaseTool(ABC):
    """Validate untrusted input/output around a student-implemented operation."""

    name: ClassVar[str]
    description: ClassVar[str]
    side_effect: ClassVar[ToolSideEffect]
    timeout_seconds: ClassVar[float] = 2.0
    input_model: ClassVar[type[BaseModel]]
    output_model: ClassVar[type[BaseModel]]

    def run(self, raw_input: dict[str, Any]) -> BaseModel:
        payload = self.input_model.model_validate(raw_input)
        result = self._run(payload)
        return self.output_model.model_validate(result)

    @abstractmethod
    def _run(self, payload: BaseModel) -> BaseModel:
        """Implement business behavior after input validation."""
        raise NotImplementedError
