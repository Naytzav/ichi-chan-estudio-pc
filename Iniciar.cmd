@echo off
cd /d "%~dp0"
py -3 -c "import sys; sys.exit(sys.version_info < (3,9))" >nul 2>&1
if not errorlevel 1 (
  py -3 lanzador.pyw
  goto fin
)
python -c "import sys; sys.exit(sys.version_info < (3,9))" >nul 2>&1
if errorlevel 1 (
  echo Instala Python 3.9 o posterior desde https://www.python.org/downloads/windows/
  echo Marca Add Python to PATH y vuelve a abrir Iniciar.cmd.
  pause
  exit /b 1
)
python lanzador.pyw
:fin
if errorlevel 1 pause
