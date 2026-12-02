# HAMK IoT - Pico Temp Sensor

Pico W reads DHT22 sensor and shows data on Web Server.
Also tries to publish to MQTT broker.

## What Works
- WiFi Connected: 192.168.1.58
- Sensor Works: Temp 23.2 C, Hum 43.2%
- Web Server Works
- Subscriber Connected to broker iot.research.hamk.fi

## MQTT Issue
Pico shows "MQTT Failed: 2" - Broker rejects Pico client ID.
Web Server still works, so sensor data is visible on web page.

## Files
- main.py - Pico W code
- subscriber.py.txt - PC subscriber code
