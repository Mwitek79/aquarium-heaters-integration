"""Water temperature and controller status sensors."""

import math

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(entity(entry, tank) for tank in entry.data["tanks"]
                       for entity in (TankTemperature, TankStatus))


class TankTemperature(TankEntity, SensorEntity):
    _attr_name = "Water temperature"
    _attr_device_class = SensorDeviceClass.TEMPERATURE
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "temperature")

    @property
    def native_value(self):
        if state := self.source(self.kind):
            try:
                value = float(state.state)
            except ValueError:
                return None
            return value if math.isfinite(value) else None
        return None

    @property
    def native_unit_of_measurement(self):
        state = self.source(self.kind)
        return state.attributes.get("unit_of_measurement") if state else None


class TankStatus(TankEntity, SensorEntity):
    _attr_name = "Heater status"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "status")

    @property
    def native_value(self):
        state = self.source(self.kind)
        return state.state if state else None
