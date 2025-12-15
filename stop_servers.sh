#!/bin/bash

# Script pour arrêter tous les serveurs MCP
echo "🛑 Stopping all MCP servers..."

# Fonction pour arrêter un serveur
stop_server() {
    local server_name=$1
    local pid_file="logs/${server_name}.pid"
    
    if [ -f "$pid_file" ]; then
        pid=$(cat "$pid_file")
        if kill -0 "$pid" 2>/dev/null; then
            echo "Stopping $server_name (PID: $pid)..."
            kill "$pid"
            rm "$pid_file"
        else
            echo "$server_name is not running"
            rm "$pid_file"
        fi
    else
        echo "No PID file found for $server_name"
    fi
}

# Arrêter tous les serveurs
stop_server "budget"
stop_server "weather"
stop_server "destination"
stop_server "currency"
stop_server "calculator"

# Alternative: tuer tous les processus Python utilisant les ports
echo ""
echo "Killing any remaining processes on MCP ports..."
for port in 3333 3334 3335 3336 3337; do
    pid=$(lsof -t -i:$port 2>/dev/null)
    if [ -n "$pid" ]; then
        echo "Killing process on port $port (PID: $pid)"
        kill -9 $pid 2>/dev/null
    fi
done

echo ""
echo "✅ All servers stopped!"