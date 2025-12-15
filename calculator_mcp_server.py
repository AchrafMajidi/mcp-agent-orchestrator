from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import math

app = FastAPI(title="Calculator MCP Server")

class CalculationRequest(BaseModel):
    expression: str

class CalculationResponse(BaseModel):
    expression: str
    result: float

def safe_eval(expression: str) -> float:
    """Safely evaluate mathematical expression"""
    # Dictionnaire de fonctions autorisées
    allowed_names = {
        'abs': abs,
        'round': round,
        'min': min,
        'max': max,
        'sum': sum,
        'pow': pow,
        'sqrt': math.sqrt,
        'pi': math.pi,
        'e': math.e
    }
    
    # Nettoyer l'expression
    expression = expression.strip()
    
    try:
        # Compiler et évaluer avec restrictions
        code = compile(expression, "<string>", "eval")
        
        # Vérifier qu'il n'y a pas de noms non autorisés
        for name in code.co_names:
            if name not in allowed_names:
                raise ValueError(f"Function '{name}' not allowed")
        
        result = eval(code, {"__builtins__": {}}, allowed_names)
        return float(result)
    
    except Exception as e:
        raise ValueError(f"Invalid expression: {str(e)}")

@app.post("/calculate", response_model=CalculationResponse)
def calculate(request: CalculationRequest):
    """Perform arithmetic calculation"""
    try:
        result = safe_eval(request.expression)
        return CalculationResponse(
            expression=request.expression,
            result=result
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Calculation error: {str(e)}")

@app.get("/tools")
def get_tools():
    """Return available tools for MCP discovery"""
    return {
        "tools": [
            {
                "name": "calculate",
                "description": "Perform arithmetic calculations. Supports +, -, *, /, **, sqrt(), abs(), etc.",
                "parameters": {
                    "expression": "string - mathematical expression to evaluate (e.g., '2 + 2', '100 * 5 + 50')"
                }
            }
        ],
        "examples": [
            "2 + 2",
            "100 * 5 / 2",
            "sqrt(16)",
            "pow(2, 3)"
        ]
    }

if __name__ == "__main__":
    print("Starting Calculator MCP Server on port 3337...")
    uvicorn.run(app, host="0.0.0.0", port=3337)