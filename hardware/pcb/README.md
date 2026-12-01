# Aquarium safety cutoff carrier · Rev A

A 94 × 64 mm, two-layer, through-hole PCB for the four-channel aquarium safety
cutoff firmware. It carries the XIAO, probe wiring and relay trigger signals.
Keep the heater AC circuits inside separate enclosed switching units. Power
and program the XIAO through its own USB-C connector.

## Parts for one board

| Ref | Qty | Part |
|---|---:|---|
| XIAO | 1 | Seeed XIAO ESP32-C6 with two 7-pin, 2.54 mm male headers |
| J9, J10 | 2 | 1×7 female socket, straight through-hole, 2.54 mm pitch |
| J1–J4 | 4 | Phoenix Contact 1843619, MCV 1,5/3-G-3,5 vertical PCB header |
| Probe plugs | 4 | Phoenix Contact 1840379, MC 1,5/3-ST-3,5 mating screw plug |
| J5–J8 | 4 | Phoenix Contact 1843606, MCV 1,5/2-G-3,5 vertical PCB header |
| Relay plugs | 4 | Phoenix Contact 1840366, MC 1,5/2-ST-3,5 mating screw plug |
| R1–R4 | 4 | 4.7 kΩ, ¼ W axial through-hole resistor, 7.62 mm pad pitch |
| R5–R8 | 4 | 10 kΩ, ¼ W axial through-hole resistor, 7.62 mm pad pitch |
| C1 | 1 | 100 nF through-hole ceramic capacitor, 5 mm lead pitch |
| C2 | 1 | 10 µF through-hole ceramic capacitor, 5 mm lead pitch, body fits 7.2 × 2.5 mm footprint |
| J11 | 1 | Optional 1×5 right-angle male pin header, 2.54 mm pitch |
| H1–H4 | 4 | M3 enclosure standoffs and screws, 3.2 mm unplated holes |

The XIAO socket row centers are 15.24 mm apart. Mount the module component side
up with its USB-C connector pointing to the edge marked USB-C AT THIS EDGE.
Use the XIAO's 3.3 V output for the DS18B20 probes. The VBUS socket pin is
unconnected on the carrier. Do not back-feed the J11 3V3 pin.

## Connector assignments

| Channel | Probe plug and data pin | Relay trigger plug and signal pin |
|---|---|---|
| 1 | J1 · D0 / GPIO0 | J5 · D4 / GPIO22 |
| 2 | J2 · D1 / GPIO1 | J6 · D5 / GPIO23 |
| 3 | J3 · D2 / GPIO2 | J7 · D7 / GPIO17 |
| 4 | J4 · D3 / GPIO21 | J8 · D10 / GPIO18 |

- **J1–J4 pins 1–3:** 3V3, DATA, GND. Use powered **3-wire DS18B20 digital
  probes**. Check each probe's wire functions before inserting it.
- **J5–J8 pins 1–2:** Active-high 3.3 V signal, GND. Use an enclosed relay
  with a compatible 3.3 V trigger input, such as the Digital Loggers IoT
  Relay II. These connectors carry trigger signals only. They supply no coil
  power and do not carry heater current.
- **J11 pins 1–5:** GND, 3V3 output, D6/GPIO16, D8/GPIO19, D9/GPIO20.
  The safety firmware does not use these three spare GPIOs.

Mounting hole centers from the top-left board corner are (4, 4), (90, 4),
(4, 60), and (90, 60) mm. Use insulated standoffs and a dry enclosure.
Allow clearance for the USB-C plug and upward removal of the terminal plugs.

## Verify the first board

Use the enclosed relay's **Normally OFF** outlet for the load. Confirm the
relay stays off while the XIAO is unpowered and during startup. Check all
four probe-to-outlet assignments and test loss of probe and overtemperature
with a lamp before attaching any heater. Leave the heater's own thermostat
in service. A relay stuck closed needs an independent cutoff in the AC path.

The KiCad 9 DRC report shows zero violations and zero unconnected items.
This board has not been fabricated or tested. The PNG shows the carrier
footprints and installed component models; the removable XIAO is omitted
so both sockets are visible.

[Seeed pin map](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/) ·
[Three-position header and mating plug](https://www.phoenixcontact.com/en-us/products/pcb-header-mcv-15-3-g-35-1843619) ·
[Two-position header and mating plug](https://www.phoenixcontact.com/en-us/products/pcb-header-mcv-15-2-g-35-1843606) ·
[Relay trigger specifications](https://www.digital-loggers.com/iot2faqs.html)
