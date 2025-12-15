#!/bin/bash

# Script pour démarrer tous les serveurs MCP
echo "🚀 Starting all MCP servers..."

# Créer un dossier pour les logs
mkdir -p logs

# Fonction pour démarrer un serveur
start_server() {
    local server_name=$1
    local server_file=$2
    local port=$3
    
    echo "Starting $server_name on port $port..."
    python3 $server_file > logs/${server_name}.log 2>&1 &
    echo $! > logs/${server_name}.pid
    sleep 2
}

# Démarrer tous les serveurs
start_server "budget" "budget_mcp_server.py" 3333
start_server "weather" "weather_mcp_server.py" 3334
start_server "destination" "destination_mcp_server.py" 3335
start_server "currency" "currency_mcp_server.py" 3336
start_server "calculator" "calculator_mcp_server.py" 3337

echo ""
echo "✅ All servers started!"
echo ""
echo "Server status:"
echo "  - Budget Calculator: http://localhost:3333"
echo "  - Weather Service: http://localhost:3334"
echo "  - Destination Search: http://localhost:3335"
echo "  - Currency Converter: http://localhost:3336"
echo "  - Calculator: http://localhost:3337"
echo ""
echo "Logs are in the 'logs' folder"
echo ""
echo "To stop all servers, run: ./stop_servers.sh"