# TEMPLATE: Start-Script für generischen Service
# Anpassen für dein Projekt:
# - Service-Logik anpassen

import os

if __name__ == "__main__":
    # Port von Railway Environment Variable (wird automatisch gesetzt)
    # Fallback: 8080 für lokale Tests
    port = int(os.getenv("PORT", "8080"))
    
    # TEMPLATE: Service-Logik hier implementieren
    print(f"Service gestartet auf Port {port}")
    
    # Beispiel: FastAPI Service
    # import uvicorn
    # uvicorn.run("src.main:app", host="0.0.0.0", port=port)
    
    # Beispiel: Anderer Service
    # while True:
    #     # Service-Logik
    #     pass

