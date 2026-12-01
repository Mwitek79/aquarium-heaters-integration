"""Configure an already paired ESPHome aquarium controller."""

import re

from .entity import DOMAIN

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow
from homeassistant.helpers import device_registry, entity_registry, selector

SOURCE_NAMES = {
    ("sensor", "Temperature"): "temperature",
    ("sensor", "Status"): "status",
    ("select", "Target"): "target",
    ("switch", "Automatic Heat"): "automatic_heat",
}


SAFETY_NAMES = {
    ("sensor", "Water Temperature"): "temperature",
    ("sensor", "Safety Status"): "status",
    ("sensor", "Safety Cutoff"): "cutoff",
    ("binary_sensor", "Outlet Command"): "outlet",
    ("button", "Reset Safety Trip"): "reset",
}


def find_channels(registry, device_id):
    """Match the stable ESPHome channel names and keep registry unique IDs."""
    legacy_channels = {}
    safety_channels = {}
    for entity in entity_registry.async_entries_for_device(registry, device_id):
        if entity.platform != "esphome" or entity.disabled or not entity.original_name:
            continue
        match = re.search(r"(?:^|\s)Tank (\d{2}) (Temperature|Status|Target|Automatic Heat)$", entity.original_name)
        if match and (key := SOURCE_NAMES.get((entity.domain, match[2]))):
            legacy_channels.setdefault(match[1], {})[key] = entity.unique_id
        for (domain, suffix), kind in SAFETY_NAMES.items():
            if entity.domain == domain and entity.original_name.endswith(f" {suffix}"):
                label = entity.original_name.removesuffix(f" {suffix}")
                safety_channels.setdefault(label, {})[kind] = entity.unique_id
                break

    if safety_channels:
        return {
            f"{slot:02d}": {**items, "default_name": label}
            for slot, (label, items) in enumerate(sorted(safety_channels.items()), 1)
            if set(items) == set(SAFETY_NAMES.values())
        }

    return {channel: items for channel, items in sorted(legacy_channels.items()) if len(items) == 4}


class AquariumHeatersConfigFlow(ConfigFlow, domain=DOMAIN):
    """Select a controller and name its tanks."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input:
            device_id = user_input["controller"]
            await self.async_set_unique_id(device_id)
            self._abort_if_unique_id_configured()
            device = device_registry.async_get(self.hass).async_get(device_id)
            channels = find_channels(entity_registry.async_get(self.hass), device_id)
            if device and channels:
                self.controller = device_id
                self.controller_name = device.name_by_user or device.name or "Aquarium Controller"
                self.channels = channels
                return await self.async_step_names()
            errors["base"] = "no_channels"

        return self.async_show_form(step_id="user", errors=errors, data_schema=vol.Schema({
            vol.Required("controller"): selector.DeviceSelector(
                selector.DeviceSelectorConfig(filter={"integration": "esphome"})
            ),
        }))

    async def async_step_names(self, user_input=None):
        errors = {}
        if user_input:
            names = {channel: user_input[f"tank_{slot}"].strip()
                     for slot, channel in enumerate(self.channels, 1)}
            if any(not name for name in names.values()) or len({n.casefold() for n in names.values()}) != len(names):
                errors["base"] = "invalid_names"
            else:
                return self.async_create_entry(title=self.controller_name, data={
                    "controller": self.controller,
                    "tanks": [{**sources, "name": names[channel], "channel": channel}
                              for channel, sources in self.channels.items()],
                })

        return self.async_show_form(step_id="names", errors=errors, data_schema=vol.Schema({
            vol.Required(f"tank_{slot}", default=items.get("default_name", f"Tank {channel}")): selector.TextSelector()
            for slot, (channel, items) in enumerate(self.channels.items(), 1)
        }))
