#!/bin/bash
# Altare / Render / Railway / VPS start script
# Listens on $PORT (Altare sets this, fallback 20000)
export PORT=${PORT:-20000}
echo "Starting ZX24 on port $PORT (Guild 3107862595, BD)"
pip install -r requirements.txt --quiet || pip install -r requirements.txt
exec python3 run_all.py
