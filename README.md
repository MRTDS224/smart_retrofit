# 🛡️ Smart Retrofit - IoT & Data for School Hygiene

**Projet développé par la Team DataBug pour la compétition d'innovation du Club A2S (INPT).**

## 📝 Présentation du Projet

Le projet **Smart Retrofit** vise à résoudre un problème sanitaire majeur dans les internats scolaires au Maroc : la négligence du tirage des chasses d'eau et le gaspillage hydrique. 

Au lieu de remplacer les infrastructures coûteuses, nous proposons un module **IoT "Retrofit"** adaptable qui :
1. **Automatise** l'hygiène (détection de présence et tirage automatique).
2. **Collecte** des données en temps réel pour la maintenance prédictive.
3. **Alerte** en cas de fuite d'eau ou de panne matérielle.

## 🚀 Stack Technique

L'architecture est conçue pour être robuste, scalable et sécurisée :

* **Edge Computing :** ESP32 programmé en **Rust** (pour la sécurité mémoire).
* **Communication :** Protocole **MQTT** (Mosquitto) pour la légèreté.
* **Data Pipeline :** Ingestion via **Python**, capable de basculer en mode **CSV Fallback** si la base de données est indisponible.
* **Stockage :** **PostgreSQL** avec l'extension **TimescaleDB** (optimisé pour les séries temporelles).
* **Visualisation :** Dashboard interactif avec **Streamlit** et **Plotly**.

## 🛠️ Installation et Lancement

### 1. Prérequis
* [Docker](https://www.docker.com/) & Docker Compose.
* Python 3.14+.
* [uv](https://docs.astral.sh/uv/getting-started/) - Gestionnaire de paquets et environnement virtuel rapide.

### 2. Installer les dépendances
```bash
# Installer les dépendances avec uv
uv sync
```

### 3. Activer l'environnement virtuel
```bash
source .venv/bin/activate  # Sur Windows: .venv\Scripts\activate
```

### 4. Lancer l'infrastructure complète
Nous avons simplifié le processus avec un script d'automatisation :

```bash
uv run run_all.py
```
*Ce script lance les containers Docker, le processeur de données, le simulateur IoT et ouvre le dashboard dans votre navigateur.*

## 📂 Structure du Projet

```text
smart_retrofit/
├── docker-compose.yml     # Infrastructure (MQTT + DB)
├── mosquitto.conf         # Configuration du broker MQTT
├── sensor_sim.py          # Simulateur de capteurs IoT (ESP32)
├── processor.py           # Pipeline d'ingestion et logique de fallback
├── dashboard.py           # Interface de visualisation Streamlit
├── run_all.py             # Script de lancement orchestré
├── data_backup.csv        # Stockage de secours (auto-généré)
└── README.md              # Documentation
```

## 📊 Fonctionnalités du Dashboard
* **Real-time Monitoring :** Visualisation immédiate des chasses déclenchées.
* **Water Impact :** Estimation de l'eau économisée grâce à l'automatisation.
* **Leak Detection :** Alertes rouges instantanées en cas d'anomalie détectée par les capteurs.
* **Robustesse :** Affichage transparent de la source de données (Live DB ou CSV Backup).

## 👥 Auteurs - Team DataBug
* **Mamadou Tahirou Diallo** - *INPT*
* **Modeste Sawadogo** - *INPT*

---
*Développé avec passion pour le Club A2S - Avril 2026.*

---

## 🔮 Future Works & Scalability

Pour transformer ce Proof of Concept en une solution industrielle nationale, nous envisageons les axes suivants :

1.  **Intelligence Artificielle & Forecasting :**
    * Implémentation d'un modèle de **Time-Series Forecasting** (ex: Prophet ou LSTM) pour prédire les pics d'affluence sanitaires et optimiser la pression d'eau en amont.
    * Détection d'anomalies avancée pour distinguer une fuite réelle d'un nettoyage intensif des locaux.

2.  **Architecture Cloud & Edge :**
    * Déploiement du backend sur un cluster **Kubernetes** pour garantir une haute disponibilité.
    * Utilisation de **WebAssembly (WASM)** avec Rust pour exécuter des scripts de traitement encore plus légers directement sur les passerelles IoT.

3.  **Gamification & Engagement :**
    * Création d'un portail étudiant permettant de suivre l'empreinte écologique de l'internat (eau économisée) pour sensibiliser les résidents au développement durable.

4.  **Hardware Final :**
    * Conception d'un PCB (Circuit Imprimé) sur mesure pour le module Retrofit afin de réduire l'encombrement et le coût de production à grande échelle.