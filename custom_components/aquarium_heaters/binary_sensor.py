"""Report the controller's outlet command."""

from homeassistant.components.binary_sensor import BinarySensorEntity

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(TankOutlet(entry, tank) for tank in entry.data["tanks"] if "outlet" in tank)


class TankOutlet(TankEntity, BinarySensorEntity):
    _attr_name = "Outlet command"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "outlet")

    @property
    def is_on(self):
        state = self.source(self.kind)
        return state.state == "on" if state else None
