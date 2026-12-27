@echo off
REM Windows Task Scheduler Setup for ApexPlanet Daily Analytics Pipeline
REM Run this script as Administrator from the repository root to schedule daily at 08:00 AM.

set REPO_DIR=%CD%
set PYTHON_EXE=%REPO_DIR%\.venv\Scripts\python.exe
set PIPELINE_SCRIPT=%REPO_DIR%\task-5\scripts\automated_pipeline.py

schtasks /Create ^
  /SC DAILY ^
  /ST 08:00 ^
  /TN "ApexPlanet_Daily_KPI_Pipeline" ^
  /TR "\"%PYTHON_EXE%\" \"%PIPELINE_SCRIPT%\"" ^
  /F

echo Scheduled task ApexPlanet_Daily_KPI_Pipeline created (runs daily at 08:00 AM).
pause
