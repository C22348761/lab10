import umqtt.robust as umqtt
from network import WLAN
import time
from machine import ADC
import json
from ws2812 import WS2812
import sensor_upb2 as sensor

BROKER_IP = "172.20.10.2"
TOPIC = b'temp/pico'
OUTPUT_PIN = 'LED'
PUB_INDENT = None

wifi = WLAN(WLAN.IF_STA)
wifi.active(True)
wifi.connect("Tadhg’s iPhone", "yoyo1234")

while not wifi.isconnected():
    print("Connecting to Wi-Fi...")
    time.sleep(1)

print("Connected! IP:", wifi.ifconfig()[0])

# --- MQTT for the PI ---
HOSTNAME = '172.20.10.2'  
PORT = 8080


mqtt = umqtt.MQTTClient(
    client_id=b'pico_2',
    server=BROKER_IP, 
    port=PORT,
    keepalive=7000
)
mqtt.connect()
latest_readings = {}

temp_sensor = ADC(4)

def read_temp():
    value = temp_sensor.read_u16()
    voltage = value * (3.3 / 65535)
    temperature = 27 - (voltage - 0.706)/0.001721
    return temperature

led = WS2812(1, 0)

def update_outputs(avg):
    if avg < 0: avg = 0
    if avg > 20: avg = 20
    s = int(avg * 12.75)
    led.set_pixel(0, s, 0, 255 - s)
    led.show()


def callback(topic, msg):
    data = json.loads(msg)
    pid = data["id"]
    temp = float(data["temp"])
    ts = float(data["time"])

    latest_readings[pid] = {"temp": temp, "time": ts}

    now = time.time()
    valid = [
        v["temp"]
        for v in latest_readings.values()
        if now - v["time"] <= 600
    ]

    if valid:
        avg = sum(valid) / len(valid)
        print("Average temp:", avg)
        update_outputs(avg)
        
        
def callback2(topic, message):
    print(f'I received message "{message}" on topic "{topic}"')
    try:
        temp = float(message)
        print(temp, temp >= 25)
        if temp >= 25:
            led.value(1)  
        else:
            led.value(0)  
    except:
        print("Invalid message")





if OUTPUT_PIN is None:
    mqtt.set_callback(callback)
    while True:
        print("Pub mode")
        temp = read_temp()
        payload = json.dumps({
            "id": PUB_INDENT,
            "temp": temp,
            "time": time.time()
        })
        mqtt.publish(TOPIC, payload)
        print("Published:", temp)
        time.sleep(2)

else:
    mqtt.set_callback(callback2)
    mqtt.subscribe(TOPIC)
    while True:
        print('hello')
        
        mqtt.wait_msg()
        
        
