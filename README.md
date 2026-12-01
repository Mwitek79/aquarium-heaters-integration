# Aquarium Heaters integration for Home Assistant

Manage paired ESPHome aquarium controllers from **Settings → Devices & services**.
Each tank appears as its own device.

## Safety cutoff mode

The **heater's built-in thermostat** handles daily temperature control.
Each ESP32 outlet has its own overtemperature cutoff and dedicated probe.

- The four-output ESPHome example in [firmware](firmware/) defaults to **72°F**
  independently on each outlet. Set the cutoff in that outlet's configuration.
- Outlets ship disarmed. At or above the configured cutoff, the corresponding
  outlet switches off and latches a trip. A failed probe after verification
  also latches. Reset requires valid probe readings and water at least 1°F
  below the cutoff. The firmware enforces these checks.
- Home Assistant shows water temperature, configured cutoff, safety status,
  outlet command and an individual **Reset safety trip** button. The outlet
  command reports what the ESP32 requested. A welded relay can still pass power.
  Independent protection against that failure requires a separate cutoff.
- The cutoff is a firmware setting. Home Assistant displays it as a sensor.

## Install and set up

1. In HACS, add [this GitHub repository](https://github.com/Mwitek79/aquarium-heaters-integration)
   as a custom repository in category **Integration**. Download **Aquarium Heaters**
   and restart Home Assistant. For manual installation copy
   custom_components/aquarium_heaters to the same location in Home Assistant's
   configuration folder, then restart.
2. To build the ESPHome example, keep the three firmware YAML files together.
   Set a private fish_heater_api_key entry in your ESPHome secrets.yaml. Use a
   locally generated Base64-encoded 32-byte key. Flash the controller and
   provision its Wi-Fi using USB Improv.
3. Pair the board through the standard **ESPHome** integration. Choose **Add
   integration → Aquarium Heaters**, select the board, and review the detected
   tank names. Repeat for each board.
4. With heaters unplugged, verify the probe labels and test each outlet using
   a lamp, including the cutoff, probe fault, and reset behavior, before use.

## Earlier thermostat firmware

Earlier ESPHome builds with Tank NN Temperature, Status, Target and Automatic
Heat entities are still supported. Existing thermostat entries retain their
preset and switch entities. If a configured board is reflashed from thermostat
mode to cutoff mode, remove its old Aquarium Heaters entry and add it again
after the ESPHome entity list has refreshed.
