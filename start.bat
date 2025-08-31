@echo off
chcp 65001 >nul
title FirstVibe Real-Time

echo.
echo FirstVibe Real-Time System Starting...
echo Claude Code will generate documents directly!
echo.

:: Check dependencies
python -c "import customtkinter" 2>nul || pip install customtkinter

:: Create communication directory
if not exist claude_communication mkdir claude_communication

:: Run Real-Time System
python start_realtime.py

pause