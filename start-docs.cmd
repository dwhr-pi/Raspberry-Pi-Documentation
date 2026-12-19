@echo off
cd /d "%~dp0"
python "%~dp0..\DietPi-Docs\scripts\start-local-docs.py" --project raspberry --open %*
if errorlevel 1 (
    echo.
    echo Dokumentationsstart fehlgeschlagen. Details stehen oben.
    pause
    exit /b 1
)
exit /b 0
