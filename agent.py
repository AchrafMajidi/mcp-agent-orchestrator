import os
import requests
from typing import Dict, Any
from dotenv import load_dotenv

from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool
from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# Charger les variables d'environnement
load_dotenv()

# Configuration des serveurs MCP
MCP_SERVERS = {
    "budget": "http://localhost:3333",
    "weather": "http://localhost:3334",
    "destination": "http://localhost:3335",
    "currency": "http://localhost:3336",
    "calculator": "http://localhost:3337"
}

# =========================
# Fonctions MCP
# =========================

def estimate_budget(input_str: str) -> str:
    try:
        destination, days = map(str.strip, input_str.split(","))
        days = int(days)

        response = requests.post(
            f"{MCP_SERVERS['budget']}/estimate_budget",
            json={"destination": destination, "days": days}
        )
        response.raise_for_status()
        data = response.json()

        return f"Estimated budget for {destination} ({days} days): {data['estimated_cost']} {data['currency']}"
    except Exception as e:
        return f"Error estimating budget: {e}"


def get_weather(input_str: str) -> str:
    try:
        destination, month = map(str.strip, input_str.split(","))
        month = int(month)

        response = requests.post(
            f"{MCP_SERVERS['weather']}/get_weather",
            json={"destination": destination, "month": month}
        )
        response.raise_for_status()
        data = response.json()

        return (
            f"Weather in {destination} (Month {month}): "
            f"{data['temperature_celsius']}°C, {data['condition']}. "
            f"{data['recommendation']}"
        )
    except Exception as e:
        return f"Error getting weather: {e}"


def search_destination(destination: str) -> str:
    try:
        response = requests.post(
            f"{MCP_SERVERS['destination']}/search_destination",
            json={"destination": destination}
        )
        response.raise_for_status()
        data = response.json()

        attractions = data.get("attractions", [])[:6]
        result = f"Top attractions in {destination}:\n"
        for i, attr in enumerate(attractions, 1):
            result += (
                f"\n{i}. {attr['name']} ({attr['category']})"
                f"\n   - {attr['description']}"
                f"\n   - Duration: {attr['estimated_duration']}\n"
            )
        return result
    except Exception as e:
        return f"Error searching destination: {e}"


def convert_currency(input_str: str) -> str:
    try:
        amount, from_currency, to_currency = map(str.strip, input_str.split(","))
        amount = float(amount)

        response = requests.post(
            f"{MCP_SERVERS['currency']}/convert_currency",
            json={
                "amount": amount,
                "from_currency": from_currency,
                "to_currency": to_currency
            }
        )
        response.raise_for_status()
        data = response.json()

        return (
            f"{data['original_amount']} {data['from_currency']} = "
            f"{data['converted_amount']} {data['to_currency']} "
            f"(Rate: {data['exchange_rate']})"
        )
    except Exception as e:
        return f"Error converting currency: {e}"


def calculate(expression: str) -> str:
    try:
        response = requests.post(
            f"{MCP_SERVERS['calculator']}/calculate",
            json={"expression": expression}
        )
        response.raise_for_status()
        data = response.json()
        return f"{data['expression']} = {data['result']}"
    except Exception as e:
        return f"Error calculating: {e}"


# =========================
# Outils LangChain
# =========================

tools = [
    Tool(
        name="search_destination",
        func=search_destination,
        description="Search for attractions in a destination. Input: destination name"
    ),
    Tool(
        name="estimate_budget",
        func=estimate_budget,
        description="Estimate budget. Input: 'destination,days'"
    ),
    Tool(
        name="get_weather",
        func=get_weather,
        description="Get weather. Input: 'destination,month'"
    ),
    Tool(
        name="convert_currency",
        func=convert_currency,
        description="Convert currency. Input: 'amount,from,to'"
    ),
    Tool(
        name="calculate",
        func=calculate,
        description="Math calculation. Input: expression"
    )
]

# =========================
# Prompt ReAct
# =========================

react_prompt = """Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: {input}
Thought: you should think step by step
Action: one of [{tool_names}]
Action Input: input to the action
Observation: result
Thought: I now know the final answer
Final Answer: the answer

Guidelines:
- Always search attractions first
- Check weather if month is mentioned
- Estimate budget
- Convert currency if requested
- Use calculator if needed

Thought: {agent_scratchpad}
"""

prompt = PromptTemplate.from_template(react_prompt)

# =========================
# LLM Ollama (LOCAL)
# =========================

llm = ChatOllama(
    model="llama3.1",  # ou mistral, phi3
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    temperature=0.7
)

# =========================
# Agent + Executor
# =========================

agent = create_react_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=15,
    handle_parsing_errors=True,
    return_intermediate_steps=True
)

# =========================
# API principale
# =========================

def run_travel_agent(user_request: str) -> Dict[str, Any]:
    try:
        result = agent_executor.invoke({"input": user_request})
        return {
            "success": True,
            "output": result["output"],
            "intermediate_steps": result.get("intermediate_steps", [])
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "output": f"Error: {e}",
            "intermediate_steps": []
        }


if __name__ == "__main__":
    test_request = "Plan a 5-day trip to Barcelona with budget in EUR"
    print(run_travel_agent(test_request)["output"])
