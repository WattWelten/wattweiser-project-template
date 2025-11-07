# TEMPLATE: Integration Client
# Anpassen für dein Projekt:
# - Client-Logik implementieren
# - API-Endpoints anpassen

import os
import requests
from typing import Optional, Dict, Any

# TEMPLATE: Anpassen für dein Projekt
INTEGRATION_API_URL = os.getenv("INTEGRATION_API_URL", "http://localhost:8000")
INTEGRATION_USE_MOCK = os.getenv("INTEGRATION_USE_MOCK", "false").lower() == "true"

class IntegrationClient:
    """Client für externe Integration"""
    
    def __init__(self, api_url: Optional[str] = None, use_mock: bool = False):
        self.api_url = api_url or INTEGRATION_API_URL
        self.use_mock = use_mock or INTEGRATION_USE_MOCK
    
    def call_api(self, endpoint: str, method: str = "GET", data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """API-Call ausführen"""
        if self.use_mock:
            return self._mock_response(endpoint, method, data)
        
        url = f"{self.api_url}{endpoint}"
        try:
            if method == "GET":
                response = requests.get(url, timeout=10)
            elif method == "POST":
                response = requests.post(url, json=data, timeout=10)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"API-Call fehlgeschlagen: {e}")
            return self._mock_response(endpoint, method, data)
    
    def _mock_response(self, endpoint: str, method: str, data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Mock-Response für Testing"""
        return {
            "status": "mock",
            "endpoint": endpoint,
            "method": method,
            "data": data or {}
        }

# TEMPLATE: Weitere Client-Methoden hier hinzufügen

