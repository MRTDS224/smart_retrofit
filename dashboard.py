import streamlit as st
import pandas as pd
import psycopg2
import plotly.express as px
import os
import time

# Configuration de la page
st.set_page_config(page_title="Smart Retrofit - DataBug", layout="wide")

# Paramètres
DB_CONFIG = {
    "host": "localhost",
    "database": "smart_retrofit",
    "user": "admin",
    "password": "databug_secret"
}
CSV_FALLBACK = "data_backup.csv"

# --- RÉCUPÉRATION DES DONNÉES ---
def load_data():
    df = pd.DataFrame()
    source = ""
    try:
        # Tentative DB
        conn = psycopg2.connect(**DB_CONFIG)
        query = "SELECT * FROM sanitaires_logs ORDER BY event_timestamp DESC"
        df = pd.read_sql_query(query, conn)
        conn.close()
        source = "PostgreSQL (Live)"
    except Exception:
        # Fallback CSV
        if os.path.exists(CSV_FALLBACK):
            df = pd.read_csv(CSV_FALLBACK)
            df['event_timestamp'] = pd.to_datetime(df['timestamp'])
            source = "CSV (Fallback Mode)"
    
    return df, source

# --- INTERFACE ---
st.title("🛡️ Smart Retrofit - Monitoring Sanitaire")
st.markdown("### *Propulsé par la Team DataBug - Compétition A2S*")

df, data_source = load_data()

if df.empty:
    st.warning("Aucune donnée disponible. Lancez le simulateur et le processeur !")
    if st.button("Actualiser"):
        st.rerun()
else:
    # Indicateur de source de données
    st.sidebar.info(f"Source : {data_source}")
    
    # 1. MÉTRIQUES CLÉS
    col1, col2, col3 = st.columns(3)
    
    total_flushes = len(df[df['event_type'].isin(['manual_flush', 'auto_flush'])])
    auto_flushes = len(df[df['event_type'] == 'auto_flush'])
    water_saved = auto_flushes * 6 # On considère 6L par oubli évité
    
    col1.metric("Total Chasses", total_flushes)
    col2.metric("Oublis Corrigés (Auto)", auto_flushes, f"{(auto_flushes/total_flushes)*100:.1f}%")
    col3.metric("Impact Sanitaire (Eau traitée)", f"{water_saved} L")

    # 2. ALERTES CRITIQUES
    leaks = df[df['event_type'] == 'leak_warning']
    if not leaks.empty:
        st.error(f"🚨 **ALERTE CRITIQUE :** {len(leaks)} anomalies détectées sur les capteurs : {', '.join(leaks['sensor_id'].unique())}")

    # 3. VISUALISATION
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Répartition des usages")
        fig_pie = px.pie(df, names='event_type', color='event_type',
                         color_discrete_map={'manual_flush':'#287850', 'auto_flush':'#2E86C1', 'leak_warning':'#CB4335'})
        st.plotly_chart(fig_pie, use_container_width=True)

    with c2:
        st.subheader("Activité par Cabine")
        fig_bar = px.bar(df.groupby('sensor_id').size().reset_index(name='counts'), 
                         x='sensor_id', y='counts', color='sensor_id')
        st.plotly_chart(fig_bar, use_container_width=True)

    # 4. DERNIERS ÉVÉNEMENTS
    st.subheader("Journal des événements récents")
    st.dataframe(df[['event_timestamp', 'sensor_id', 'event_type', 'water_liters']].head(10), use_container_width=True)

    # Auto-refresh
    if st.button("Actualiser les données"):
        st.rerun()

st.info("🔄 Actualisation automatique toutes les 10 secondes")
time.sleep(10)
st.rerun()