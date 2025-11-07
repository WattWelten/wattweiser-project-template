# TEMPLATE: Streamlit Dashboard Application
# Anpassen für dein Projekt:
# - Seiten hinzufügen
# - Visualisierungen anpassen
# - API-Integration anpassen

import streamlit as st
import os

# Page Config
st.set_page_config(
    page_title="Dashboard",  # TEMPLATE: Anpassen
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration (optional)
API_URL = os.getenv("API_URL", "http://localhost:8000")
API_TOKEN = os.getenv("API_TOKEN", "")
USE_API = os.getenv("USE_API", "false").lower() == "true"

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Seite wählen",
    ["Übersicht", "Details"]  # TEMPLATE: Seiten anpassen
)

# Main Content
if page == "Übersicht":
    st.title("Dashboard Übersicht")  # TEMPLATE: Anpassen
    
    st.markdown("""
    ## Willkommen im Dashboard
    
    Dies ist ein Template-Dashboard. Anpassen für dein Projekt.
    """)
    
    # Beispiel: Metriken
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Metrik 1", "100")  # TEMPLATE: Anpassen
    with col2:
        st.metric("Metrik 2", "200")  # TEMPLATE: Anpassen
    with col3:
        st.metric("Metrik 3", "300")  # TEMPLATE: Anpassen

elif page == "Details":
    st.title("Details")  # TEMPLATE: Anpassen
    
    st.markdown("""
    ## Details-Seite
    
    Hier können detaillierte Informationen angezeigt werden.
    """)
    
    # TEMPLATE: Weitere Inhalte hier hinzufügen

# TEMPLATE: Weitere Seiten hier hinzufügen

