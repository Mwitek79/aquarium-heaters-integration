# ESP32-CAM aquarium cameras

These configurations are for two AI-Thinker-style ESP32-CAM boards with
OV2640 cameras and PSRAM. Verify the exact hardware before flashing.
The XIAO ESP32-C6 on the aquarium carrier handles all heater cutoffs.

1. Keep all three YAML files together. Build aquarium-camera-1.yaml and
   aquarium-camera-2.yaml, one per camera. The shared ai-thinker-camera.yaml
   package contains the camera pin assignments.
2. In your local ESPHome secrets.yaml, define separate 32-byte Base64 API
   encryption keys as aquarium_camera_1_api_key and aquarium_camera_2_api_key.
   Keep secrets.yaml out of the repository.
3. Flash one board at a time over USB and provision Wi-Fi with Improv Serial.
   Pair each camera through the ESPHome integration in Home Assistant.
4. Find the actual camera entity IDs in Home Assistant, then add two
   Picture Entity cards with live camera view to the dashboard that shows
   the tank temperatures.

Both configurations passed ESPHome validation and source generation.
Camera hardware and live streams are pending bench testing.

[ESPHome camera configuration reference](https://esphome.io/components/esp32_camera/)
