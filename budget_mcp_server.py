from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Budget Calculator MCP Server")

class BudgetRequest(BaseModel):
    destination: str
    days: int

class BudgetResponse(BaseModel):
    destination: str
    days: int
    estimated_cost: float
    currency: str

# Base de données de coûts par destination (USD par jour)
DESTINATION_COSTS = {
    "barcelona": 120,
    "paris": 150,
    "tokyo": 130,
    "new york": 180,
    "london": 160,
    "rome": 110,
    "dubai": 140,
    "bangkok": 80,
    "amsterdam": 145,
    "berlin": 100,
    "default": 100
}

@app.post("/estimate_budget", response_model=BudgetResponse)
def estimate_budget(request: BudgetRequest):
    """Estimate travel budget in USD based on destination and days"""
    destination_lower = request.destination.lower()
    
    # Trouver le coût de base pour la destination
    base_cost = DESTINATION_COSTS.get(destination_lower, DESTINATION_COSTS["default"])
    
    total_cost = base_cost * request.days
    
    return BudgetResponse(
        destination=request.destination,
        days=request.days,
        estimated_cost=total_cost,
        currency="USD"
    )

@app.get("/tools")
def get_tools():
    """Return available tools for MCP discovery"""
    return {
        "tools": [
            {
                "name": "estimate_budget",
                "description": "Estimate travel budget in USD based on destination and number of days",
                "parameters": {
                    "destination": "string - name of the destination city",
                    "days": "integer - number of days for the trip"
                }
            }
        ]
    }

if __name__ == "__main__":
    print("Starting Budget Calculator MCP Server on port 3333...")
    uvicorn.run(app, host="0.0.0.0", port=3333)