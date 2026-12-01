"""Controller presets exposed as native Home Assistant selects."""

from homeassistant.components.select import SelectEntity
from homeassistant.exceptions import HomeAssistantError

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(TankPreset(entry, tank) for tank in entry.data["tanks"] if "target" in tank)


class TankPreset(TankEntity, SelectEntity):
    _attr_name = "Temperature preset"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "target")

    @property
    def options(self):
        state = self.source(self.kind)
        return list(state.attributes.get("options", [])) if state else []

    @property
    def current_option(self):
        state = self.source(self.kind)
        return state.state if state else None

    async def async_select_option(self, option):
        if option not in self.options:
            raise HomeAssistantError("Choose a preset offered by the aquarium controller.")
        await self.send("select", "select_option", option=option)
