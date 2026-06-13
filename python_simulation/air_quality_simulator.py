import time
import json
import random
import paho.mqtt.client as mqtt

# --- Cloud Configuration Channels ---
MQTT_BROKER = "broker.hivemq.com"
TOPIC_DATA = "airquality/node1/data"

# Default baseline values for simulation parameters
current_scenario = "NORMAL"

# Callback triggered when successfully linking to the MQTT network broker
def on_connect(client, userdata, flags, rc):
    print(f"\n[SIMULATOR CORE] Transmitting node active. Network status code: {rc}")
    print(f"📡 Publishing live environmental data packages to topic: '{TOPIC_DATA}'")

# Initialize the virtual telemetry transmission node
sim_client = mqtt.Client("VirtualAirQualityNode")
sim_client.on_connect = on_connect

# Establish the connection link to the public HiveMQ cluster
sim_client.connect(MQTT_BROKER, 1883, 60)
sim_client.loop_start() # Spin up background network thread loops

print("\n=========================================================")
print("     IoT ENVIRONMENTAL MONITORING SIMULATION WORKSPACE   ")
print("=========================================================")
print("Select an environmental profile to simulate outdoor conditions:")
print(" 1 -> Clean Air / Normal Atmosphere (Green Zone)")
print(" 2 -> Moderate Urban Pollution / Dense Traffic Exhaust")
print(" 3 -> Hazardous Industrial Smoke / Critical Gas Leakage Alert")

try:
    while True:
        user_choice = input("\nEnter Target Environment Configuration (1, 2, or 3): ").strip()
        
        if user_choice == "1":
            current_scenario = "NORMAL"
        elif user_choice == "2":
            current_scenario = "MODERATE"
        elif user_choice == "3":
            current_scenario = "HAZARDOUS"
        else:
            print("Invalid profile token. Choose 1, 2, or 3.")
            continue

        print(f"\nStreaming 5 dynamic sensor telemetry updates for state: [{current_scenario}]...")
        
        for _ in range(5):
            if current_scenario == "NORMAL":
                # Clean baseline atmosphere metrics
                gas_index = random.randint(120, 350)     # Normal MQ135 analog read parameters
                pm25 = random.randint(10, 35)            # PM2.5 within safe AQI levels (ug/m3)
                pm10 = random.randint(15, 45)            # Coarse dust particulate matter count
                temp = random.uniform(24.0, 28.0)        # Stable ambient temperature (Celsius)
                hum = random.uniform(40.0, 55.0)         # Standard atmospheric relative humidity
            
            elif current_scenario == "MODERATE":
                # City traffic exhaust congestion simulation parameters
                gas_index = random.randint(600, 950)     # Elevated nitrogen dioxide and CO emissions
                pm25 = random.randint(65, 115)           # Fine particulates scaling past safety limits
                pm10 = random.randint(85, 140)          # Visible soot concentrations accumulating
                temp = random.uniform(30.0, 34.0)        # Heat-island urban tracking variables
                hum = random.uniform(30.0, 38.0)         # Dry air profile from high urban combustion
            
            elif current_scenario == "HAZARDOUS":
                # Factory chimney release or localized gas line breach parameters
                gas_index = random.randint(1800, 2900)   # Massive spikes detected on MQ135 sensor logic
                pm25 = random.randint(280, 480)          # Dense particulate toxicity levels
                pm10 = random.randint(350, 650)          # Extreme micro-particle pollution saturation
                temp = random.uniform(38.0, 44.0)        # Thermal exhaust spike metrics
                hum = random.uniform(15.0, 22.0)         # Incineration humidity drops

            # Structure the telemetry readings array into an optimized industry JSON payload
            payload = {
                "temp": round(temp, 1),
                "hum": round(hum, 1),
                "gas": gas_index,
                "pm25": pm25,
                "pm10": pm10
            }
            
            # Flush data string across the cloud network line to the public broker topic
            sim_client.publish(TOPIC_DATA, json.dumps(payload))
            print(f"📡 Broadcast Node Stream -> Temp: {payload['temp']}°C | Hum: {payload['hum']}% | Gas: {payload['gas']} | PM2.5: {payload['pm25']} µg/m³")
            time.sleep(2) # Stream telemetry updates into the pipeline every 2 seconds
            
except KeyboardInterrupt:
    print("\nPowering down virtual environmental telemetry node configuration.")
    sim_client.loop_stop()