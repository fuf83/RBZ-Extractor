@echo off
set SCRIPT_DIR=%~dp0
set SCRIPT_DIR=%SCRIPT_DIR:~0,-1%

reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.rbz\shell\Extract RBZ" /ve /d "Extract RBZ" /f

reg add "HKEY_CLASSES_ROOT\SystemFileAssociations\.rbz\shell\Extract RBZ\command" ^
 /ve /d "\"%SCRIPT_DIR%\extract_rbz.bat\" \"%%V\"" /f

echo Installed successfully.
pause
