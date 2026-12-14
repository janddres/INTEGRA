
@echo off

REM Ir a la carpeta donde se encuentra este BAT.
cd /d "%~dp0"

REM Activar el entorno virtual.
call venv\Scripts\activate.bat

REM Comprobar que Flask está disponible.
python -c "import flask" 2>nul
if errorlevel 1 (
    echo ERROR: Flask no esta instalado en este entorno.
    pause
    exit /b 1
)

REM Abrir el navegador.
start "" http://127.0.0.1:5000/

REM Iniciar la aplicacion Flask.
python web\app.py

REM Mantener la consola abierta si Flask se detiene.
pause
