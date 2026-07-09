#!/usr/bin/env bash
set -e
export PORT=43839
export PYTHONUNBUFFERED=1
if [ -f "./requirements.txt" ]; then
  pip install -r requirements.txt -q
fi
uvicorn app.main:app --host 0.0.0.0 --port $PORT
