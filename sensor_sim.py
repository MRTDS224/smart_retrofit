import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime

# Configuration du Broker (Docker)
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "internat/sanitaires/events"

# Liste de cabines fictives pour la simulation
CABINES = ["B1-C1", "B1-C2", "B1-C3", "B2-C1", "B2-C2"]

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connecté au Broker MQTT de la Team DataBug")
    else:
        print(f"❌ Échec de connexion, code : {rc}")

# Initialisation du client
client = mqtt.Client()
client.on_connect = on_connect

try:
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
except Exception as e:
    print(f"❌ Erreur : Impossible de se connecter au broker. Vérifie que Docker tourne. {e}")
    exit(1)

client.loop_start()

print("🚀 Simulation IoT lancée... Appuyez sur Ctrl+C pour arrêter.")

try:
    while True:
        cabine = random.choice(CABINES)
        
        # Simulation de différents types d'événements
        event_roll = random.random()
        
        if event_roll < 0.6:
            event_type = "manual_flush"
            presence_duration = random.randint(30, 180)
        elif event_roll < 0.9:
            event_type = "auto_flush" # Cas où l'étudiant a oublié
            presence_duration = random.randint(30, 180)
        else:
            event_type = "leak_warning" # Simulation d'une anomalie
            presence_duration = 0

        # Construction du Payload JSON
        payload = {
            "sensor_id": cabine,
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "presence_duration_sec": presence_duration,
            "water_consumption_liters": 6.0 if event_type != "leak_warning" else 0.5
        }

        # Publication du message
        message = json.dumps(payload)
        client.publish(MQTT_TOPIC, message)
        
        print(f"📡 [DATA] {cabine} sent: {event_type}")
        
        # Attendre entre 2 et 5 secondes avant le prochain événement
        time.sleep(random.randint(2, 5))

except KeyboardInterrupt:
    print("\nStopping simulation...")
    client.loop_stop()
    client.disconnect()