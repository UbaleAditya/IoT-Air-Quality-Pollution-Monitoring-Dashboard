import os
import json
import csv
from datetime import datetime
import paho.mqtt.client as mqtt
from fpdf import FPDF

# --- System Configuration ---
MQTT_BROKER = "broker.hivemq.com"
TOPIC_DATA = "airquality/node1/data"
CSV_FILE_PATH = os.path.join("data", "air_quality_history.csv")

os.makedirs("data", exist_ok=True)

# Initialize our CSV tracking spreadsheet database if missing
if not os.path.exists(CSV_FILE_PATH):
    with open(CSV_FILE_PATH, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Temperature (C)", "Humidity (%)", "Gas Index", "PM2.5 (ug/m3)", "AQI Score", "Classification"])

# Standard US-EPA AQI Breakpoint Interpolation Engine for Particulate Matter PM2.5
def calculate_pm25_aqi(pm25):
    if pm25 <= 12.0:
        return round(((50 - 0) / (12.0 - 0.0)) * (pm25 - 0.0) + 0)
    elif pm25 <= 35.4:
        return round(((100 - 51) / (35.4 - 12.1)) * (pm25 - 12.1) + 51)
    elif pm25 <= 55.4:
        return round(((150 - 101) / (55.4 - 35.5)) * (pm25 - 35.5) + 101)
    elif pm25 <= 150.4:
        return round(((200 - 151) / (150.4 - 55.5)) * (pm25 - 55.5) + 151)
    elif pm25 <= 250.4:
        return round(((300 - 201) / (250.4 - 150.5)) * (pm25 - 150.5) + 201)
    else:
        return round(((500 - 301) / (500.0 - 250.5)) * (pm25 - 250.5) + 301)

# Classifies AQI score profiles into standardized community public health flags
def get_aqi_classification(aqi):
    if aqi <= 50: return "GOOD", "🟢"
    elif aqi <= 100: return "MODERATE", "🟡"
    elif aqi <= 200: return "UNHEALTHY", "🔴"
    else: return "HAZARDOUS", "⚫"

# Generates a polished PDF summary report for municipal compliance data analytics
def generate_pdf_report():
    print("\n📊 Compiling Regional Environmental Air Quality History Report...")
    pdf = FPDF()
    pdf.add_page()
    
    # Report Header Block
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(190, 10, "Smart City Air Quality & Emissions Audit Ledger", ln=True, align='C')
    pdf.set_font("Arial", '', 10)
    pdf.cell(190, 10, f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align='C')
    pdf.ln(10)

    # Table Column Headers
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(40, 8, "Timestamp", 1)
    pdf.cell(25, 8, "Temp (C)", 1)
    pdf.cell(25, 8, "Humidity (%)", 1)
    pdf.cell(25, 8, "Gas Index", 1)
    pdf.cell(25, 8, "PM2.5 (ug)", 1)
    pdf.cell(20, 8, "AQI", 1)
    pdf.cell(30, 8, "Classification", 1)
    pdf.ln()

    # Retrieve data rows from CSV historical records
    pdf.set_font("Arial", '', 9)
    if os.path.exists(CSV_FILE_PATH):
        with open(CSV_FILE_PATH, mode='r') as f:
            reader = csv.reader(f)
            next(reader)  # Skip table header row
            
            # Read last 15 elements to maintain clean layout scaling on a single page
            rows = list(reader)[-15:]
            for row in rows:
                pdf.cell(40, 8, row[0], 1)
                pdf.cell(25, 8, row[1], 1)
                pdf.cell(25, 8, row[2], 1)
                pdf.cell(25, 8, row[3], 1)
                pdf.cell(25, 8, row[4], 1)
                pdf.cell(20, 8, row[5], 1)
                pdf.cell(30, 8, row[6], 1)
                pdf.ln()
    
    report_output_path = os.path.join("reports", "environmental_audit_report.pdf")
    os.makedirs("reports", exist_ok=True)
    pdf.output(report_output_path)
    print(f"📑 [SUCCESS]: Polished environmental database PDF generated at: {report_output_path}")

# Callback triggered upon initializing a solid connection to the network cluster
def on_connect(client, userdata, flags, rc):
    print("\n[SUCCESS] Central Analytics Platform connected to Cloud Broker grid.")
    client.subscribe(TOPIC_DATA)
    print("🤖 Analytics parsing engine active. Awaiting network telemetry payloads...")

# Callback triggered when incoming data arrives from our sensor simulator node
def on_message(client, userdata, msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        # Decode the string and parse JSON parameters safely
        payload = json.loads(msg.payload.decode("utf-8"))
        temp = payload["temp"]
        hum = payload["hum"]
        gas = payload["gas"]
        pm25 = payload["pm25"]
        
        # Calculate dynamic index analytics
        aqi_score = calculate_pm25_aqi(pm25)
        class_label, emoji = get_aqi_classification(aqi_score)

        print(f"\n🍃 Telemetry Data Intercepted [{timestamp}]")
        print(f" ├── Climate: {temp}°C | Humidity: {hum}%")
        print(f" ├── MQ135 Gas Volatiles Index: {gas}")
        print(f" ├── Particulate Profile: PM2.5 = {pm25} µg/m³")
        print(f" └── Calculated AQI Status Score: {aqi_score} -> {emoji} {class_label}")

        # Emergency System Warning Alert Triggers
        if class_label in ["UNHEALTHY", "HAZARDOUS"] or gas > 1200:
            print("\n ⚠️⚠️ [CRITICAL ENVIRONMENT ALARM]: METRIC EXCEEDS HEALTH SAFETY REGULATIONS!")
            print(" 🚨 Action Plan: Dispatch public warning advisory notices across region zones immediately.")

        # Permanently write data array strings into our CSV tracking document
        with open(CSV_FILE_PATH, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, temp, hum, gas, pm25, aqi_score, class_label])
            
    except Exception as e:
        print(f"❌ [ERROR]: Failed parsing environmental data payload string: {str(e)}")

# Initialize system backend network connection core
backend_client = mqtt.Client("CentralControlCore")
backend_client.on_connect = on_connect
backend_client.on_message = on_message
backend_client.connect(MQTT_BROKER, 1883, 60)

import threading
threading.Thread(target=backend_client.loop_forever, daemon=True).start()

# --- Interactive System Shell Menu ---
try:
    while True:
        print("\n=========================================================")
        print("         IoT SMART ENVIRONMENTS CONTROL MONITOR SHELL     ")
        print("=========================================================")
        print(" Available Operators:")
        print("  [REPORT] -> Compile dynamic regional PDF air quality charts")
        print("  [EXIT]   -> Power down telemetry parsing console engine")
        
        command_input = input("\nEnter Target Action Keyword: ").strip().upper()
        
        if command_input == "REPORT":
            generate_pdf_report()
        elif command_input == "EXIT":
            print("Shutting down environmental master terminal modules safely.")
            break
        else:
            print("Keyword unrecognized. Use REPORT or EXIT.")
except KeyboardInterrupt:
    print("\nExiting dashboard monitor engine loop environment.")