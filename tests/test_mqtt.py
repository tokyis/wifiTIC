"""MQTT payload handling."""
from __future__ import annotations

from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry

from .conftest import entity_id, publish


async def test_live_payload_is_read(
    hass: HomeAssistant, init_integration: MockConfigEntry, mqtt_teleinfo: dict
) -> None:
    """A real captured payload reaches the entities."""
    await publish(hass, mqtt_teleinfo)
    assert hass.states.get(entity_id(hass, init_integration, "tic_state")).state == "ok"
    assert hass.states.get(entity_id(hass, init_integration, "tariff_period")).state == "Toutes heures"
