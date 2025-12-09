@echo off
reg delete "HKEY_CLASSES_ROOT\SystemFileAssociations\.rbz\shell\Extract RBZ" /f
echo Uninstalled.
pause
