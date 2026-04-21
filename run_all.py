import subprocess
import time
import sys

def start():
    print("🚀 [1/4] Démarrage de l'infrastructure Docker...")
    subprocess.Popen(["docker-compose", "up", "-d"])
    time.sleep(15) # Attendre que la DB soit prête

    print("🚀 [2/4] Démarrage du Processeur (Ingestion)...")
    subprocess.Popen([sys.executable, "processor.py"])

    print("🚀 [3/4] Démarrage du Simulateur IoT...")
    subprocess.Popen([sys.executable, "sensor_sim.py"])

    print("🚀 [4/4] Lancement du Dashboard Streamlit...")
    print("\n--- LE DASHBOARD VA S'OUVRIR DANS VOTRE NAVIGATEUR ---")
    subprocess.run(["streamlit", "run", "dashboard.py"])

if __name__ == "__main__":
    try:
        start()
    except KeyboardInterrupt:
        print("\nArrêt de tous les services...")