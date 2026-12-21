"""Complete tests for the week 01 teaching example."""

import pytest
from pydantic import ValidationError

from agentrunlite.tools.example_temperature import (
    TemperatureCheckInput,
    TemperatureCheckOutput,
    classify_temperature,
)


@pytest.mark.parametrize(
    ("temperature", "expected"),
    [
        (20, "normal"),
        (59.9, "normal"),
        (60, "warning"),
        (79.9, "warning"),
        (80, "critical"),
        (105, "critical"),
    ],
)
def test_temperature_boundaries(temperature: float, expected: str) -> None:
    result = classify_temperature(TemperatureCheckInput(temperature_celsius=temperature))
    assert result == TemperatureCheckOutput(status=expected)


@pytest.mark.parametrize("temperature", [-51, 201])
def test_temperature_out_of_range(temperature: float) -> None:
    with pytest.raises(ValidationError):
        TemperatureCheckInput(temperature_celsius=temperature)


def test_extra_field_is_rejected() -> None:
    with pytest.raises(ValidationError):
        TemperatureCheckInput.model_validate({"temperature_celsius": 30, "unit": "C"})
