@echo off
set SCRIPT_DIR=%~dp0

for %%i in (python.exe) do set PYTHON=%%~$PATH:i

"%PYTHON%" "%SCRIPT_DIR%\unpack_rbz.py" %*
