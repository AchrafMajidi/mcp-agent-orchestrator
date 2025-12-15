# 🤖 Agentic Travel Planning Assistant

An AI-powered travel planning system using LangChain agents and Model Context Protocol (MCP) for external tool integration.

## 📋 Features

- **Intelligent Agent**: Uses ReAct (Reasoning + Acting) pattern for autonomous decision-making
- **Multi-Tool Integration**: 5 specialized MCP servers for different functionalities
- **Interactive GUI**: Streamlit-based interface for easy interaction
- **Transparent Reasoning**: View agent's thought process and tool calls

## 🛠️ Tools Available

1. **Budget Calculator** - Estimates travel costs based on destination and duration
2. **Weather Service** - Provides weather information for planning activities
3. **Destination Search** - Discovers attractions and activities
4. **Currency Converter** - Converts budget to preferred currency
5. **Calculator** - Performs mathematical operations

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

### 3. Start MCP Servers

```bash
chmod +x start_servers.sh stop_servers.sh
./start_servers.sh
```

### 4. Run the Application

```bash
streamlit run app.py
```

## 📖 Usage Examples

- "Plan a 5-day trip to Barcelona with budget in EUR"
- "I want to visit Paris for 7 days in July"
- "Plan a week in Tokyo with activities and budget"

## 🏗️ Architecture

```
User Request → Streamlit GUI → LangChain Agent → MCP Tools → Response
```

## 🧪 Testing Individual Components

### Test MCP Server
```bash
curl -X POST http://localhost:3333/estimate_budget \
  -H "Content-Type: application/json" \
  -d '{"destination": "Barcelona", "days": 5}'
```

### Test Agent Directly
```bash
python agent.py
```

## 📝 Project Structure

```
agentic-travel-assistant/
├── budget_mcp_server.py       # Budget calculation tool
├── weather_mcp_server.py      # Weather information tool
├── destination_mcp_server.py  # Attraction search tool
├── currency_mcp_server.py     # Currency conversion tool
├── calculator_mcp_server.py   # Mathematical operations tool
├── agent.py                   # LangChain agent logic
├── app.py                     # Streamlit GUI
├── start_servers.sh           # Start all servers
├── stop_servers.sh            # Stop all servers
├── requirements.txt           # Python dependencies
└── .env                       # API keys (not in git)
```

## 🔧 Troubleshooting

### Servers won't start
- Check if ports 3333-3337 are available: `lsof -i :3333`
- Kill conflicting processes: `kill -9 $(lsof -t -i:3333)`

### Agent errors
- Verify all servers are running: check status in Streamlit sidebar
- Check logs in `logs/` folder
- Ensure API key is valid in `.env`

## 📊 Expected Output

The agent will:
1. Search for attractions in the destination
2. Get weather information
3. Estimate budget
4. Convert currency (if requested)
5. Generate a comprehensive itinerary

## 🎓 Learning Objectives

- ✅ Understanding agentic AI principles
- ✅ Working with Model Context Protocol (MCP)
- ✅ Building autonomous agents with LangChain
- ✅ Tool selection and orchestration
- ✅ Creating interactive AI applications

## 📚 References

- [LangChain Documentation](https://python.langchain.com/)
- [MCP Specification](https://modelcontextprotocol.io/)
- [Streamlit Docs](https://docs.streamlit.io/)

---

**Lab**: Agentic AI with External Tools  
**Institution**: [Your University]  
**Date**: December 2024