"""Water temperature and controller status sensors."""

import math

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass

from .entity import TankEntity


async def async_setup_entry(hass, entry, async_add_entities):
    entities = []
    for tank in entry.data["tanks"]:
        entities.extend((TankTemperature(entry, tank), TankStatus(entry, tank)))
        if "cutoff" in tank:
            entities.append(TankCutoff(entry, tank))
    async_add_entities(entities)


class TemperatureSensor(TankEntity, SensorEntity):
    _attr_device_class = SensorDeviceClass.TEMPERATURE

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


class TankTemperature(TemperatureSensor):
    _attr_name = "Water temperature"
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "temperature")


class TankCutoff(TemperatureSensor):
    _attr_name = "Safety cutoff"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "cutoff")


class TankStatus(TankEntity, SensorEntity):
    _attr_name = "Heater status"

    def __init__(self, entry, tank):
        super().__init__(entry, tank, "status")
        if "cutoff" in tank:
            self._attr_name = "Safety status"

    @property
    def native_value(self):
        state = self.source(self.kind)
        return state.state if state else None
