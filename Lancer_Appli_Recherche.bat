@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Lancement de l appli Recherche Saint-Etienne et Metropole...
where py >nul 2>&1 && (
    py serveur_local.py
    if errorlevel 1 pause
    goto :eof
)
where python >nul 2>&1 && (
    python serveur_local.py
    if errorlevel 1 pause
    goto :eof
)
echo Python n est pas installe ou pas dans le PATH.
echo Installez Python depuis https://www.python.org/ puis relancez ce fichier.
pause
