"""Single- and three-phase meters: combined values and per-phase entities."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry

from custom_components.wifitic.phases import (
    is_three_phase,
    max_current,
    mean_voltage,
    phase_values,
    total_apparent_power,
)

from .conftest import entity_id, publish

FIXTURES = Path(__file__).parent / "fixtures"


def payload(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text())


TRI_STANDARD = payload("mqtt_teleinfo_tri_standard.json")  # captured
TRI_HISTORIC = payload("teleinfo_tri_historic_synthetic.json")
MONO_STANDARD = payload("teleinfo_mono_standard_synthetic.json")


# ------------------------------------------------------------------ helpers


def test_helpers_on_three_phase_standard() -> None:
    assert is_three_phase(TRI_STANDARD)
    assert phase_values(TRI_STANDARD, "app") == [404, 561, 586]
    assert total_apparent_power(TRI_STANDARD) == 1551
    assert max_current(TRI_STANDARD) == 3
    assert mean_voltage(TRI_STANDARD) == 229.3  # (232 + 227 + 229) / 3


def test_helpers_on_three_phase_historic() -> None:
    """Historic mode: no per-phase power and no voltage, total in papp_g."""
    assert is_three_phase(TRI_HISTORIC)
    assert phase_values(TRI_HISTORIC, "app") is None
    assert total_apparent_power(TRI_HISTORIC) == 1550
    assert max_current(TRI_HISTORIC) == 3
    assert mean_voltage(TRI_HISTORIC) is None


def test_helpers_on_single_phase() -> None:
    """One phase: every combined value is that phase's value."""
    assert not is_three_phase(MONO_STANDARD)
    assert total_apparent_power(MONO_STANDARD) == 1189
    assert max_current(MONO_STANDARD) == 5
    assert mean_voltage(MONO_STANDARD) == 230


def test_meter_type_flag_wins() -> None:
    """counter.type 2 marks a three-phase meter even before phases arrive."""
    assert is_three_phase({"counter": {"type": 2}})
    assert not is_three_phase({"counter": {"type": 1}})
    assert not is_three_phase({})


@pytest.mark.parametrize(
    "phases",
    [
        [{"app": 400}, {"app": 500}, {}],  # one phase missing its value
        [{"app": 400}, {"app": "n/a"}, {"app": 500}],  # invalid value
        [{"app": 400}, None, {"app": 500}],  # malformed entry
        [],
    ],
)
def test_no_partial_total(phases) -> None:
    """A missing phase gives no total rather than the sum of the others."""
    data = {"consumption": {"phases": phases}}
    assert phase_values(data, "app") is None
    assert total_apparent_power(data) is None


# ------------------------------------------------------------- integration


@pytest.mark.parametrize(
    ("rest_teleinfo", "expected", "aggregated"),
    [
        (TRI_STANDARD, {"apparent_power": "1551", "estimated_import_power": "1473", "current": "3", "voltage": "229.3"}, True),
        (TRI_HISTORIC, {"apparent_power": "1550", "estimated_import_power": "1472", "current": "3", "voltage": "unavailable"}, True),
        (MONO_STANDARD, {"apparent_power": "1189", "estimated_import_power": "1130", "current": "5", "voltage": "230"}, False),
    ],
    ids=["tri-standard", "tri-historic", "mono-standard"],
)
async def test_combined_sensors(
    hass: HomeAssistant, init_integration: MockConfigEntry, rest_teleinfo: dict, expected: dict, aggregated: bool
) -> None:
    """Existing entities show the whole meter; single-phase values are unchanged."""
    await publish(hass, rest_teleinfo)
    for key, value in expected.items():
        state = hass.states.get(entity_id(hass, init_integration, key))
        assert state.state == value, key
        if aggregated and value != "unavailable":
            assert "phase_aggregation" in state.attributes, key
        else:
            assert "phase_aggregation" not in state.attributes, key
