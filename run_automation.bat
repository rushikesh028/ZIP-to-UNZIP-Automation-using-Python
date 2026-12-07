
@echo off
title ZIP Extraction Automation

cd /d "%~dp0"

echo Starting ZIP Extraction...
python main.py

echo.
echo Automation completed.
pause
