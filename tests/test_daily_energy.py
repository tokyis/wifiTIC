"""Daily imported energy ("Énergie soutirée aujourd'hui")."""
from __future__ import annotations

import pytest
from homeassistant.components.sensor import SensorStateClass
from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry

from custom_components.wifitic.sensor import consumption_total

from .conftest import entity_id, publish, with_counters


@pytest.mark.parametrize(
    ("counters", "expected"),
    [
        ([{"value": 43414118}], 43414118),  # Base: a single index
        ([{"value": 10}, {"value": 20}], 30),  # HP/HC
        ([{"value": 1}, {"value": 2}, {"value": 3}, {"value": 4}], 10),  # Zen Flex
        ([], None),
        ([{"value": 10}, {"value": "invalid"}], None),
        ([{"value": 10}, {}], None),
        (None, None),
    ],
)
def test_consumption_total(counters, expected) -> None:
    """The total covers every index of the contract, whatever their number."""
    data = {"consumption": {"counters": counters}} if counters is not None else {}
    assert consumption_total(data) == expected


async def test_single_index_contract(
    hass: HomeAssistant, init_integration: MockConfigEntry, mqtt_teleinfo: dict
) -> None:
    """A Base contract (one index) gets a daily value; it used to stay unavailable."""
    daily = entity_id(hass, init_integration, "consumption_today")

    await publish(hass, with_counters(mqtt_teleinfo, 43414123))
    assert hass.states.get(daily).state == "0"

    await publish(hass, with_counters(mqtt_teleinfo, 43414623))
    state = hass.states.get(daily)
    assert state.state == "500"
    # Midnight reset must be a new cycle for statistics, not negative energy.
    assert state.attributes["state_class"] == SensorStateClass.TOTAL_INCREASING


async def test_index_count_change_starts_new_baseline(
    hass: HomeAssistant, init_integration: MockConfigEntry, mqtt_teleinfo: dict
) -> None:
    """A different set of indexes is not counted as consumption."""
    daily = entity_id(hass, init_integration, "consumption_today")

    await publish(hass, with_counters(mqtt_teleinfo, 1000))
    await publish(hass, with_counters(mqtt_teleinfo, 1100))
    assert hass.states.get(daily).state == "100"

    # Contract change: a second index appears, total jumps by 50 kWh.
    await publish(hass, with_counters(mqtt_teleinfo, 1100, 50000))
    assert hass.states.get(daily).state == "100"

    await publish(hass, with_counters(mqtt_teleinfo, 1150, 50000))
    assert hass.states.get(daily).state == "150"