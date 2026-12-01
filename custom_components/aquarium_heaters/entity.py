"""Shared entity state and command routing."""

from homeassistant.const import STATE_UNAVAILABLE, STATE_UNKNOWN
from homeassistant.core import callback
from homeassistant.helpers import entity_registry
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.event import async_track_state_change_event

DOMAIN = "aquarium_heaters"
DOMAINS = {
    "temperature": "sensor", "status": "sensor", "target": "select",
    "automatic_heat": "switch", "cutoff": "sensor", "outlet": "binary_sensor",
    "reset": "button",
}


class TankEntity(Entity):
    """Map one tank entity to its original ESPHome channel."""

    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, entry, tank, kind):
        self.tank = tank
        self.kind = kind
        self._source_ids = {}
        self._untrack = None
        identifier = f"{entry.entry_id}_{tank['channel']}"
        self._attr_unique_id = f"{identifier}_{kind}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, identifier)},
            name=tank["name"],
            model="ESPHome aquarium channel",
        )

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self._bind_sources()
        self.async_on_remove(self.hass.bus.async_listen(
            entity_registry.EVENT_ENTITY_REGISTRY_UPDATED, self._registry_updated
        ))
        self.async_on_remove(self._remove_tracking)

    @callback
    def _remove_tracking(self):
        if self._untrack:
            self._untrack()
            self._untrack = None

    @callback
    def _registry_updated(self, event):
        if self._bind_sources():
            self.async_write_ha_state()

    @callback
    def _bind_sources(self):
        registry = entity_registry.async_get(self.hass)
        source_ids = {kind: registry.async_get_entity_id(domain, "esphome", self.tank[kind])
                      for kind, domain in DOMAINS.items() if kind in self.tank}
        if source_ids == self._source_ids:
            return False
        self._remove_tracking()
        self._source_ids = source_ids
        active = [entity_id for entity_id in source_ids.values() if entity_id]
        if active:
            self._untrack = async_track_state_change_event(self.hass, active, self._source_updated)
        return True

    @callback
    def _source_updated(self, event):
        self.async_write_ha_state()

    def source(self, kind):
        entity_id = self._source_ids.get(kind)
        state = self.hass.states.get(entity_id) if entity_id else None
        return state if state and state.state not in (STATE_UNAVAILABLE, STATE_UNKNOWN) else None

    @property
    def available(self):
        return self.source(self.kind) is not None

    async def send(self, domain, service, **data):
        await self.hass.services.async_call(
            domain, service, {"entity_id": self._source_ids[self.kind], **data},
            blocking=True, context=self._context,
        )
