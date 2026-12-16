#!/bin/bash
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

echo "============================================================"
echo "🌾 GramSetu AI - Starting Application on Mac"
echo "============================================================"

# Check python3
if ! command -v python3 &> /dev/null
then
    echo "[!] python3 could not be found. Please install Python."
    exit 1
fi

# Ensure Ollama is running and gramsetu-ai model is registered
export PATH="$HOME/.local/bin:/usr/local/bin:/opt/homebrew/bin:$PATH"
if command -v ollama &> /dev/null; then
    if ! curl -s http://localhost:11434/api/tags >/dev/null 2>&1; then
        echo "⚡ Starting local Ollama engine..."
        nohup ollama serve >/tmp/gramsetu_ollama.log 2>&1 &
        sleep 2
    fi
    if ! ollama list 2>/dev/null | grep -q "gramsetu-ai"; then
        echo "🧠 Building GramSetu AI local model from Modelfile..."
        ollama create gramsetu-ai -f "$DIR/Modelfile" || true
    fi
fi

export AUTO_OPEN=1
python3 server.py --open
