# TEMPLATE: Start-Script für Streamlit Dashboard
# Anpassen für dein Projekt:
# - app_path: Pfad zur Streamlit-App anpassen

import os
import subprocess
import sys

if __name__ == "__main__":
    # Port von Railway Environment Variable (wird automatisch gesetzt)
    # Fallback: 8080 für lokale Tests
    port = int(os.getenv("PORT", "8080"))
    
    # Streamlit starten
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "dash/app.py",  # TEMPLATE: Pfad zur Streamlit-App anpassen
        "--server.port", str(port),
        "--server.address", "0.0.0.0",
        "--server.headless", "true"
    ])

