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

## PCB and camera files

- [XIAO carrier PCB, parts list, and fabrication files](hardware/pcb/)
- [Two ESP32-CAM configurations and setup instructions](firmware/cameras/)

## Four-outlet wiring diagram

This matches the [four-outlet firmware](firmware/fish-safety-cutoffs-1.yaml)
for the Seeed XIAO ESP32-C6. Use the same channel number for the probe,
relay, and heater outlet.

```mermaid
flowchart LR
    P1["Tank 01 · DS18B20 DATA"] ---|"D0 / GPIO0"| ESP["Seeed XIAO ESP32-C6"]
    P2["Tank 02 · DS18B20 DATA"] ---|"D1 / GPIO1"| ESP
    P3["Tank 03 · DS18B20 DATA"] ---|"D2 / GPIO2"| ESP
    P4["Tank 04 · DS18B20 DATA"] ---|"D3 / GPIO21"| ESP
    ESP -->|"D4 / GPIO22 → trigger +"| R1["Relay 01"]
    ESP -->|"D5 / GPIO23 → trigger +"| R2["Relay 02"]
    ESP -->|"D7 / GPIO17 → trigger +"| R3["Relay 03"]
    ESP -->|"D10 / GPIO18 → trigger +"| R4["Relay 04"]
    R1 -->|"Normally OFF receptacle"| H1["Heater 01"]
    R2 -->|"Normally OFF receptacle"| H2["Heater 02"]
    R3 -->|"Normally OFF receptacle"| H3["Heater 03"]
    R4 -->|"Normally OFF receptacle"| H4["Heater 04"]
```

### Repeat these low-voltage connections on each channel

```text
DS18B20 probe                           Enclosed relay trigger

XIAO 3V3 ───────── Probe VDD            XIAO output pin ─┬── Trigger +
    │                                                   │
  4.7 kΩ                                              10 kΩ
    │                                                   │
XIAO data pin ──── Probe DATA           XIAO GND ────────┴── Trigger −

XIAO GND ───────── Probe GND
```

- Each probe has its own **4.7 kΩ pull-up** from DATA to 3V3. Verify the
  probe's wire functions with its manufacturer. Follow the
  [Seeed board pin map](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/)
  and [ESPHome 1-Wire guide](https://esphome.io/components/one_wire/).
- Each output has its own **10 kΩ pull-down** from its GPIO to GND.
  The diagram assumes an **active-high 3.3 V trigger**, such as the
  [Digital Loggers IoT Relay II](https://www.digital-loggers.com/iot2faqs.html).
  Check trigger polarity and confirm the relay defaults off with the ESP32
  unplugged and while it boots.
- Power the ESP32 through USB. Plug each enclosed relay into a
  **GFCI-protected receptacle** and each heater into its matching relay's
  **Normally OFF** outlet. Keep plugs and electronics dry and use heater
  cord drip loops. The ESP32 wiring in the diagram is low voltage.
- A **300 W, 120 V** heater draws **2.5 A**. Verify the heater nameplate,
  switching unit rating, cord rating, and total load on each branch circuit.
  Test all four channels with a lamp before connecting heaters.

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
