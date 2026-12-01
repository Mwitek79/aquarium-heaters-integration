"""Home Assistant integration for ESPHome aquarium controllers."""

from homeassistant.const import Platform

PLATFORMS = [Platform.SENSOR, Platform.SELECT, Platform.SWITCH, Platform.BINARY_SENSOR, Platform.BUTTON]


async def async_setup_entry(hass, entry):
    """Expose the configured controller's tanks."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass, entry):
    """Remove the controller's entities."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
