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

### 1. Prérequis Globaux
* [Docker](https://www.docker.com/) & Docker Compose.
* Python 3.9+.
* [uv](https://docs.astral.sh/uv/getting-started/) - Gestionnaire de paquets et environnement virtuel rapide.

### 1.1 Prérequis Système (Linux/Fedora)
Sur les systèmes **Fedora** ou **RHEL**, assurez-vous que Docker est correctement configuré :

```bash
# Démarrer le daemon Docker
sudo systemctl start docker

# Ajouter l'utilisateur au groupe docker (pour éviter les problèmes de permission)
sudo usermod -aG docker $USER
newgrp docker  # Appliquer sans redémarrer

# Vérifier que Docker fonctionne
docker ps
```

**Note SELinux :** Ce projet utilise le flag `:Z` dans les volumes Docker pour garantir l'accès aux fichiers de configuration sur les systèmes sécurisés (Fedora, RHEL). Aucune configuration supplémentaire n'est nécessaire.

### 2. Installer les Dépendances
```bash
# Installer les dépendances avec uv (gestion intelligente du venv)
uv sync
```

Cela crée automatiquement un environnement virtuel `.venv/` et installe toutes les dépendances :
- `paho-mqtt>=2.1.0` (API MQTT v2)
- `psycopg2-binary` (Driver PostgreSQL)
- `streamlit` (Dashboard)
- `pandas` & `plotly` (Data visualization)

### 3. Lancer l'Infrastructure

#### Option 1 : Automatisée (Recommandée)
Un script unifié gère tout :

```bash
uv run run_all.py
```

**Ce que fait ce script :**
1. Démarre les containers Docker (MQTT Broker + PostgreSQL/TimescaleDB)
2. Lance le **Processeur** (ingestion de données)
3. Lance le **Simulateur IoT** (ESP32 simulé)
4. Ouvre le **Dashboard Streamlit** dans votre navigateur

#### Option 2 : Terminaux Séparés (Pour une visibilité maximale en démo)
Idéale pour les présentations ou le débogage :

**Terminal 1 - Infrastructure :**
```bash
docker-compose up -d
# Vérifier que les services sont prêts
docker-compose logs -f
```

**Terminal 2 - Processeur (Ingestion des données) :**
```bash
uv run processor.py
```

**Terminal 3 - Simulateur IoT :**
```bash
uv run sensor_sim.py
```

**Terminal 4 - Dashboard :**
```bash
uv run streamlit run dashboard.py
# Le dashboard s'ouvre automatiquement sur http://localhost:8501
```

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

## �️ Résilience des Données

Le système intègre une **logique de Mode Dégradé** pour garantir la continuité de service :

**Architecture de Sauvegarde :**
1. **Priorité 1 (Temps réel)** → PostgreSQL/TimescaleDB
   - Données structurées pour analyse avancée
   - Optimisé pour les séries temporelles
   - Idéal pour la production en internat

2. **Priorité 2 (Fallback)** → Fichier CSV local (`data_backup.csv`)
   - Activé automatiquement si PostgreSQL est indisponible
   - Garantit aucune perte de données lors de coupures réseau
   - Synchronisation automatique au redémarrage

**Détection Automatique :**
Le Dashboard Streamlit affiche transparemment la source de données :
- ✅ **PostgreSQL (Live)** - Connexion active à la DB
- ⚠️ **CSV (Fallback Mode)** - Mode dégradé actif

Cette résilience est **critique** pour un déploiement en internat où la disponibilité 24/7 est essentielle.

---

## �👥 Auteurs - Team DataBug
* **Mamadou Tahirou Diallo** - *INPT*
* **Modeste Savadogo** - *INPT*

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