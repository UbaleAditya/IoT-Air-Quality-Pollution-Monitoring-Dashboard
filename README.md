# IoT-Based Air Quality & Pollution Monitoring Dashboard

An environmental telematics platform featuring an ESP32 edge gateway firmware architecture, asynchronous cloud data ingestion via MQTT, and a localized Python tracking dashboard implementing the US-EPA AQI algorithm alongside automated PDF emissions report generation.

---

## 🏢 Architecture & Data Pipeline

The project architecture forms an asynchronous data pipeline broken down into three distinct operational layers:

```text
┌──────────────────────┐         (WiFi / JSON)        ┌──────────────────────┐
│  Virtual Sensor Node │ ───────────────────────────> │   Cloud MQTT Broker  │
│  (ESP32 / MQ135 / PM)│                              │ (HiveMQ Cluster Grid)│
└──────────────────────┘                              └──────────────────────┘
                                                                 │
                                                                 │ (Paho-MQTT Sub)
                                                                 ▼
                                                      ┌──────────────────────┐
                                                      │  Python Data Engine  │
                                                      └──────────────────────┘
                                                                 │
                                                     ┌───────────┴───────────┐
                                                     ▼                       ▼
                                            ┌─────────────────┐     ┌─────────────────┐
                                            │ Live Alert CLI  │     │ Persistent CSV  │
                                            └─────────────────┘     └─────────────────┘