from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from datetime import datetime

app = FastAPI(title="Weather MCP Server")

class WeatherRequest(BaseModel):
    destination: str
    month: int  # 1-12

class WeatherResponse(BaseModel):
    destination: str
    month: int
    temperature_celsius: float
    condition: str
    recommendation: str

# Base de données météo typique par destination et mois
WEATHER_DATA = {
    "barcelona": {
        1: {"temp": 13, "condition": "Mild", "rec": "Light jacket recommended"},
        4: {"temp": 16, "condition": "Pleasant", "rec": "Perfect for outdoor activities"},
        7: {"temp": 28, "condition": "Hot", "rec": "Beach weather, stay hydrated"},
        10: {"temp": 19, "condition": "Mild", "rec": "Great for sightseeing"}
    },
    "paris": {
        1: {"temp": 5, "condition": "Cold", "rec": "Winter coat needed"},
        4: {"temp": 12, "condition": "Cool", "rec": "Spring jacket recommended"},
        7: {"temp": 20, "condition": "Warm", "rec": "Perfect weather for walking"},
        10: {"temp": 12, "condition": "Cool", "rec": "Autumn jacket recommended"}
    },
    "tokyo": {
        1: {"temp": 6, "condition": "Cold", "rec": "Winter clothing needed"},
        4: {"temp": 14, "condition": "Pleasant", "rec": "Cherry blossom season!"},
        7: {"temp": 26, "condition": "Hot & Humid", "rec": "Stay hydrated, use AC"},
        10: {"temp": 18, "condition": "Pleasant", "rec": "Excellent for outdoor activities"}
    }
}

def get_season_data(destination: str, month: int):
    """Get weather data for destination and month"""
    dest_data = WEATHER_DATA.get(destination.lower(), {})
    
    # Trouver le mois le plus proche dans les données
    if month in dest_data:
        return dest_data[month]
    
    # Si pas de données exactes, estimer selon la saison
    if month in [12, 1, 2]:
        return {"temp": 8, "condition": "Cold", "rec": "Warm clothing recommended"}
    elif month in [3, 4, 5]:
        return {"temp": 15, "condition": "Mild", "rec": "Light jacket recommended"}
    elif month in [6, 7, 8]:
        return {"temp": 25, "condition": "Warm", "rec": "Summer clothing"}
    else:
        return {"temp": 16, "condition": "Cool", "rec": "Light jacket recommended"}

@app.post("/get_weather", response_model=WeatherResponse)
def get_weather(request: WeatherRequest):
    """Get typical weather for a destination and month"""
    weather_info = get_season_data(request.destination, request.month)
    
    return WeatherResponse(
        destination=request.destination,
        month=request.month,
        temperature_celsius=weather_info["temp"],
        condition=weather_info["condition"],
        recommendation=weather_info["rec"]
    )

@app.get("/tools")
def get_tools():
    """Return available tools for MCP discovery"""
    return {
        "tools": [
            {
                "name": "get_weather",
                "description": "Get typical weather conditions for a destination and month",
                "parameters": {
                    "destination": "string - name of the destination city",
                    "month": "integer - month number (1-12)"
                }
            }
        ]
    }

if __name__ == "__main__":
    print("Starting Weather MCP Server on port 3334...")
    uvicorn.run(app, host="0.0.0.0", port=3334)