from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uvicorn

app = FastAPI(title="Destination Search MCP Server")

class DestinationRequest(BaseModel):
    destination: str

class Activity(BaseModel):
    name: str
    category: str
    description: str
    estimated_duration: str

class DestinationResponse(BaseModel):
    destination: str
    attractions: List[Activity]

# Base de données d'attractions par destination
DESTINATIONS = {
    "barcelona": [
        {"name": "Sagrada Familia", "category": "Architecture", 
         "description": "Iconic unfinished basilica by Gaudí", "estimated_duration": "2-3 hours"},
        {"name": "Park Güell", "category": "Park", 
         "description": "Colorful park with amazing city views", "estimated_duration": "2 hours"},
        {"name": "Las Ramblas", "category": "Street", 
         "description": "Famous tree-lined pedestrian street", "estimated_duration": "1-2 hours"},
        {"name": "Gothic Quarter", "category": "Historic District", 
         "description": "Medieval streets and Roman ruins", "estimated_duration": "3 hours"},
        {"name": "Barceloneta Beach", "category": "Beach", 
         "description": "Popular city beach", "estimated_duration": "Half day"},
        {"name": "Casa Batlló", "category": "Architecture", 
         "description": "Modernist building by Gaudí", "estimated_duration": "1.5 hours"}
    ],
    "paris": [
        {"name": "Eiffel Tower", "category": "Monument", 
         "description": "Iconic iron tower with city views", "estimated_duration": "2-3 hours"},
        {"name": "Louvre Museum", "category": "Museum", 
         "description": "World's largest art museum", "estimated_duration": "Half day"},
        {"name": "Notre-Dame", "category": "Cathedral", 
         "description": "Gothic cathedral on Île de la Cité", "estimated_duration": "1 hour"},
        {"name": "Champs-Élysées", "category": "Avenue", 
         "description": "Famous avenue with shops and cafes", "estimated_duration": "2 hours"},
        {"name": "Montmartre", "category": "District", 
         "description": "Artistic hilltop neighborhood", "estimated_duration": "3 hours"}
    ],
    "tokyo": [
        {"name": "Senso-ji Temple", "category": "Temple", 
         "description": "Ancient Buddhist temple in Asakusa", "estimated_duration": "2 hours"},
        {"name": "Shibuya Crossing", "category": "Landmark", 
         "description": "World's busiest pedestrian crossing", "estimated_duration": "30 minutes"},
        {"name": "Tokyo Skytree", "category": "Tower", 
         "description": "Tallest structure in Japan", "estimated_duration": "2 hours"},
        {"name": "Meiji Shrine", "category": "Shrine", 
         "description": "Shinto shrine in a forest", "estimated_duration": "1.5 hours"},
        {"name": "Tsukiji Outer Market", "category": "Market", 
         "description": "Famous seafood and food market", "estimated_duration": "2 hours"}
    ],
    "rome": [
        {"name": "Colosseum", "category": "Ancient Monument", 
         "description": "Iconic ancient amphitheater", "estimated_duration": "2-3 hours"},
        {"name": "Vatican Museums", "category": "Museum", 
         "description": "World-renowned art collection", "estimated_duration": "Half day"},
        {"name": "Trevi Fountain", "category": "Fountain", 
         "description": "Baroque fountain, toss a coin!", "estimated_duration": "30 minutes"},
        {"name": "Roman Forum", "category": "Archaeological Site", 
         "description": "Ancient Roman city center", "estimated_duration": "2 hours"},
        {"name": "Pantheon", "category": "Monument", 
         "description": "Ancient Roman temple", "estimated_duration": "1 hour"}
    ]
}

@app.post("/search_destination", response_model=DestinationResponse)
def search_destination(request: DestinationRequest):
    """Search for attractions and activities in a destination"""
    destination_lower = request.destination.lower()
    
    attractions = DESTINATIONS.get(destination_lower, [
        {"name": "City Center", "category": "General", 
         "description": "Explore the main area", "estimated_duration": "Flexible"},
        {"name": "Local Markets", "category": "Shopping", 
         "description": "Experience local culture", "estimated_duration": "2 hours"},
        {"name": "Main Museum", "category": "Culture", 
         "description": "Learn about local history", "estimated_duration": "3 hours"}
    ])
    
    activities = [Activity(**attr) for attr in attractions]
    
    return DestinationResponse(
        destination=request.destination,
        attractions=activities
    )

@app.get("/tools")
def get_tools():
    """Return available tools for MCP discovery"""
    return {
        "tools": [
            {
                "name": "search_destination",
                "description": "Search for tourist attractions, landmarks, and activities in a destination",
                "parameters": {
                    "destination": "string - name of the destination city"
                }
            }
        ]
    }

if __name__ == "__main__":
    print("Starting Destination Search MCP Server on port 3335...")
    uvicorn.run(app, host="0.0.0.0", port=3335)