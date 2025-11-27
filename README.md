# Lab10 - Raspberry Pi Pico Temperature Sensor & LED Control

A MicroPython project for Raspberry Pi Pico that reads temperature data, publishes/subscribes to MQTT, and controls WS2812 RGB LEDs based on temperature readings.

## Features

- **Temperature Sensing**: Reads temperature from the Pico's internal ADC sensor
- **MQTT Communication**: Publishes or subscribes to temperature data via MQTT
- **WS2812 LED Control**: Visual feedback using RGB LEDs with color-coded temperature display
- **Protobuf Support**: Lightweight protobuf implementation for structured message serialization
- **WiFi Connectivity**: Connects to WiFi network for network communication

## Hardware Requirements

- Raspberry Pi Pico (or Pico W)
- WS2812 RGB LED strip (optional, for visual feedback)
- WiFi network access

## Software Requirements

- MicroPython firmware for Raspberry Pi Pico
- MQTT broker (configured at `172.20.10.2:8080`)

## Project Structure

- `sub.py` - Main application script (MQTT publisher/subscriber)
- `ws2812.py` - WS2812 LED driver using PIO (Programmable I/O)
- `uprotobuf.py` - Lightweight protobuf implementation for MicroPython
- `sensor_upb2.py` - Protobuf message definitions for sensor data

## Configuration

Edit `sub.py` to configure:

- **WiFi Credentials**: Update SSID and password (line 16)
- **MQTT Broker**: Set `BROKER_IP` and `PORT` (lines 9, 25-26)
- **MQTT Topic**: Change `TOPIC` (line 10)
- **LED Pin**: Configure WS2812 pin number (line 46)

## Usage

### Publisher Mode

Set `OUTPUT_PIN = None` in `sub.py` to enable publisher mode. The device will:
- Read temperature from internal sensor
- Publish temperature data to MQTT topic every 2 seconds

### Subscriber Mode

Set `OUTPUT_PIN = 'LED'` in `sub.py` to enable subscriber mode. The device will:
- Subscribe to MQTT topic
- Receive temperature data from other publishers
- Calculate average temperature from valid readings (within 10 minutes)
- Control WS2812 LEDs based on average temperature:
  - Blue to red gradient based on temperature (0-20°C range)
  - LED turns on if temperature >= 25°C

## WS2812 LED Control

The `WS2812` class provides:
- Individual pixel control (`pixels_set`)
- Fill all pixels (`pixels_fill`)
- Color chase animation (`color_chase`)
- Rainbow cycle animation (`rainbow_cycle`)

## Protobuf Messages

- `TimeMessage`: Hour, minute, second fields
- `SensorreadingMessage`: Temperature, publisher ID, and timestamp

## License

MIT

