from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Currency Converter MCP Server")

class CurrencyRequest(BaseModel):
    amount: float
    from_currency: str
    to_currency: str

class CurrencyResponse(BaseModel):
    original_amount: float
    from_currency: str
    converted_amount: float
    to_currency: str
    exchange_rate: float

# Taux de change approximatifs (USD comme base)
EXCHANGE_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 149.50,
    "CAD": 1.36,
    "AUD": 1.53,
    "CHF": 0.88,
    "CNY": 7.24,
    "INR": 83.12,
    "MAD": 10.10,  # Dirham marocain
    "AED": 3.67,   # Dirham des EAU
    "MXN": 17.15,
    "BRL": 4.97
}

@app.post("/convert_currency", response_model=CurrencyResponse)
def convert_currency(request: CurrencyRequest):
    """Convert amount from one currency to another"""
    from_curr = request.from_currency.upper()
    to_curr = request.to_currency.upper()
    
    # Vérifier que les devises sont supportées
    if from_curr not in EXCHANGE_RATES:
        from_curr = "USD"
    if to_curr not in EXCHANGE_RATES:
        to_curr = "USD"
    
    # Convertir via USD comme monnaie intermédiaire
    amount_in_usd = request.amount / EXCHANGE_RATES[from_curr]
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_curr]
    
    # Calculer le taux de change direct
    exchange_rate = EXCHANGE_RATES[to_curr] / EXCHANGE_RATES[from_curr]
    
    return CurrencyResponse(
        original_amount=request.amount,
        from_currency=from_curr,
        converted_amount=round(converted_amount, 2),
        to_currency=to_curr,
        exchange_rate=round(exchange_rate, 4)
    )

@app.get("/supported_currencies")
def get_supported_currencies():
    """Get list of supported currencies"""
    return {
        "currencies": list(EXCHANGE_RATES.keys()),
        "base_currency": "USD"
    }

@app.get("/tools")
def get_tools():
    """Return available tools for MCP discovery"""
    return {
        "tools": [
            {
                "name": "convert_currency",
                "description": "Convert amount from one currency to another using current exchange rates",
                "parameters": {
                    "amount": "float - amount to convert",
                    "from_currency": "string - source currency code (e.g., USD, EUR, MAD)",
                    "to_currency": "string - target currency code"
                }
            }
        ]
    }

if __name__ == "__main__":
    print("Starting Currency Converter MCP Server on port 3336...")
    uvicorn.run(app, host="0.0.0.0", port=3336)