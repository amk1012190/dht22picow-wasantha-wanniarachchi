import network
import socket
import time
import dht
from machine import Pin
from umqtt.simple import MQTTClient
import ubinascii
import machine

WIFI_SSID = "Zyxel_C461"
WIFI_PASSWORD = "RJ834PL8NP"
BROKER = "iot.research.hamk.fi"
MQTT_TOPIC_TEMP = "hamk/wasantha/temperature"
MQTT_TOPIC_HUM = "hamk/wasantha/humidity"
CLIENT_ID = "pico_wasantha_999"

led = Pin("LED", Pin.OUT)
sensor = dht.DHT22(Pin(28))
led.off()

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(WIFI_SSID, WIFI_PASSWORD)
print("WiFi Connecting...")
while not wlan.isconnected():
    time.sleep(0.5)
print("WiFi Connected:", wlan.ifconfig()[0])

try:
    client = MQTTClient(CLIENT_ID, BROKER)
    client.connect()
    print("MQTT Connected")
except Exception as e:
    print("MQTT Failed, Web will still work:", e)
    client = None
def read_and_send():
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print("Temp:", temp, "Hum:", hum)
        if client:
            client.publish(MQTT_TOPIC_TEMP, str(temp))
            client.publish(MQTT_TOPIC_HUM, str(hum))
        led.on()
        time.sleep(1)
        led.off()
        return f"Temp: {temp} C, Hum: {hum} %"
    except Exception as e:
        return f"Error: {e}"

def web_page(msg):
    return f"""<html><head><title>Pico W Control</title></head>
    <body><h1>DHT22 Remote Control</h1>
    <p>{msg}</p>
    <a href="/press"><button style="font-size:30px;">SEND SENSOR DATA</button></a>
    </body></html>"""

s = socket.socket()
s.bind(('', 80))
s.listen(5)
print("Web Server Ready, IP:", wlan.ifconfig()[0])

while True:
    conn, addr = s.accept()
    request = conn.recv(1024).decode()
    msg = "Press Button"
    if "/press" in request:
        msg = read_and_send()
    response = web_page(msg)
    conn.send("HTTP/1.1 200 OK\nContent-Type: text/html\n\n" + response)
    conn.close()