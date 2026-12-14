@echo off
REM Robot Lab launcher for Windows
cd /d "%~dp0"
uv run --locked check.py
pause
