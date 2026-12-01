"""Expose the controller's per-outlet trip reset."""

from homeassistant.components.button import ButtonEntity
from homeassistant.exceptions import HomeAssistantError

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(TankReset(entry, tank) for tank in entry.data["tanks"] if "reset" in tank)


class TankReset(TankEntity, ButtonEntity):
    _attr_name = "Reset safety trip"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "reset")

    @property
    def available(self):
        # HA buttons are unknown until first pressed, even when online.
        entity_id = self._source_ids.get("reset")
        state = self.hass.states.get(entity_id) if entity_id else None
        return bool(state and state.state != "unavailable" and self.source("status"))

    async def async_press(self):
        if not self.available:
            raise HomeAssistantError("The safety controller is unavailable.")
        await self.send("button", "press")
