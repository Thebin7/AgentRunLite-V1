"""Fully worked teaching example; not part of the production tool registry."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TemperatureCheckInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    temperature_celsius: float = Field(ge=-50, le=200)


class TemperatureCheckOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["normal", "warning", "critical"]


def classify_temperature(payload: TemperatureCheckInput) -> TemperatureCheckOutput:
    """Classify temperature using explicit, testable teaching boundaries."""
    value = payload.temperature_celsius
    if value >= 80:
        status = "critical"
    elif value >= 60:
        status = "warning"
    else:
        status = "normal"
    return TemperatureCheckOutput(status=status)
