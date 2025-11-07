# TEMPLATE: Start-Script für FastAPI Backend
# Anpassen für dein Projekt:
# - app_path: Pfad zur FastAPI-App anpassen

import os
import uvicorn

if __name__ == "__main__":
    # Port von Railway Environment Variable (wird automatisch gesetzt)
    # Fallback: 8080 für lokale Tests
    port = int(os.getenv("PORT", "8080"))
    
    # FastAPI App starten
    uvicorn.run(
        "src.api.main:app",  # TEMPLATE: Pfad zur FastAPI-App anpassen
        host="0.0.0.0",
        port=port,
        log_level="info"
    )

