"""Automatic heat enable with controller status and probe checks."""

from homeassistant.components.switch import SwitchEntity
from homeassistant.exceptions import HomeAssistantError

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(TankHeat(entry, tank) for tank in entry.data["tanks"] if "automatic_heat" in tank)


class TankHeat(TankEntity, SwitchEntity):
    _attr_name = "Automatic heat"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "automatic_heat")

    @property
    def is_on(self):
        state = self.source(self.kind)
        return state.state == "on" if state else None

    async def async_turn_on(self, **kwargs):
        if self.is_on:
            return
        target = self.source("target")
        status = self.source("status")
        if (self.is_on is None or not self.source("temperature") or not status
                or status.state != "Automatic heat off" or not target
                or target.state == "Off" or target.state not in target.attributes.get("options", [])):
            raise HomeAssistantError("The controller must be armed, have a valid probe, and have a temperature preset.")
        await self.send("switch", "turn_on")

    async def async_turn_off(self, **kwargs):
        if not self.available:
            raise HomeAssistantError("The aquarium controller is unavailable.")
        await self.send("switch", "turn_off")
