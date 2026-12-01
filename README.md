# Aquarium Heaters integration for Home Assistant

Manage ESPHome aquarium controllers from **Settings → Devices & services**.
Each tank appears as its own Home Assistant device with water temperature,
heater status, a preset selector, and an automatic-heat switch. There is no
dashboard card or YAML configuration required to create those devices.

## Install

When using a GitHub copy, add its URL to HACS under **Custom repositories** with
category **Integration**, then download **Aquarium Heaters**. For a manual
install, copy custom_components/aquarium_heaters from this package to the same
path under your Home Assistant configuration directory. Restart Home Assistant
after installing.

Pair the controller through the standard ESPHome integration. Then choose
**Add integration → Aquarium Heaters**, select the controller, and enter the
tank names in channel order. Repeat for each board. Use the native tank
devices on any dashboard.

## Compatible firmware

The integration expects one ESPHome entity of each type for each channel whose
original names follow this convention:

| Entity type | Original ESPHome name |
|---|---|
| Temperature sensor | Tank 01 Temperature |
| Status sensor | Tank 01 Status |
| Preset select | Tank 01 Target |
| Automatic heat switch | Tank 01 Automatic Heat |

This matches the Aquarium Heaters ESPHome firmware. The actual Home Assistant
entity IDs may be different. The integration follows the ESPHome entity
registry, so Home Assistant entity ID renames are supported. Each preset comes
from the source select's allowlist. The ESP32 retains heater control,
temperature limits, and probe fault handling. Enabling heat through this
integration requires an armed controller, a valid probe and an active preset.

## Existing dashboards

The earlier Aquarium Heaters dashboard card can continue to use the ESPHome
entities. To use the new integration entities instead, add the tank devices to
a dashboard after configuring this integration. Installing the integration does
not toggle the ESPHome outputs or change their presets.
