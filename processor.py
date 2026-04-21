import paho.mqtt.client as mqtt
import json
import psycopg2
import csv
import os
from datetime import datetime

# Configuration
MQTT_BROKER = "localhost"
MQTT_TOPIC = "internat/sanitaires/events"
DB_CONFIG = {
    "host": "localhost",
    "database": "smart_retrofit",
    "user": "admin",
    "password": "databug_secret"
}
CSV_FALLBACK = "data_backup.csv"

# --- INITIALISATION DE LA TABLE DB ---
def init_db():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sanitaires_logs (
                id SERIAL PRIMARY KEY,
                sensor_id TEXT,
                event_timestamp TIMESTAMP,
                event_type TEXT,
                duration INT,
                water_liters FLOAT
            );
        """)
        conn.commit()
        cur.close()
        conn.close()
        print("✅ Base de données prête.")
    except Exception as e:
        print(f"⚠️ Mode dégradé : DB indisponible ({e}).")

# --- FONCTION DE SAUVEGARDE (AVEC FALLBACK) ---
def save_data(data):
    success = False
    # 1. Tentative vers PostgreSQL
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO sanitaires_logs (sensor_id, event_timestamp, event_type, duration, water_liters)
            VALUES (%s, %s, %s, %s, %s)
        """, (data['sensor_id'], data['timestamp'], data['event_type'], 
              data['presence_duration_sec'], data['water_consumption_liters']))
        conn.commit()
        cur.close()
        conn.close()
        print(f"🗄️ [DB] Data saved for {data['sensor_id']}")
        success = True
    except Exception as e:
        print(f"❌ Erreur DB : {e}. Basculement vers CSV...")

    # 2. Fallback vers CSV (si DB échoue ou en complément)
    if not success:
        file_exists = os.path.isfile(CSV_FALLBACK)
        with open(CSV_FALLBACK, mode='a', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=data.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(data)
        print(f"📄 [CSV] Data appended to {CSV_FALLBACK}")

# --- CALLBACKS MQTT ---
def on_connect(client, userdata, flags, reason_code, properties=None):
    print(f"🔌 Connecté au flux MQTT (Code: {reason_code})")
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        save_data(payload)
    except Exception as e:
        print(f"⚠️ Erreur parsing JSON : {e}")

# --- MAIN ---
if __name__ == "__main__":
    init_db()
    client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    try:
        client.connect(MQTT_BROKER, 1883, 60)
        print("🎧 En écoute des capteurs... (Ctrl+C pour stopper)")
        client.loop_forever()
    except KeyboardInterrupt:
        print("\nArrêt du processeur.")