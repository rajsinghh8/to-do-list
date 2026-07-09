@echo off
set PORT=43839
set PYTHONUNBUFFERED=1
if exist requirements.txt pip install -r requirements.txt -q
uvicorn app.main:app --host 0.0.0.0 --port %PORT%
