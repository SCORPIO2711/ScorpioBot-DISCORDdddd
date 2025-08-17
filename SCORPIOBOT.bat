@echo off
title 🚀 Lancement de ScorpioBot
color 0A

:: Dossier du bot
set "BAT_DIR=C:\Users\Sacha\Desktop\SCORPIOBOT"
set "BOT_PATH=%BAT_DIR%\bot.py"

:: Affichage stylé
echo.
echo ███████╗ ██████╗  ██████╗██████╗  ██████╗ ██╗ ██████╗ ██████╗ 
echo ██╔════╝██╔═══██╗██╔════╝██╔══██╗██╔═══██╗██║██╔════╝██╔═══██╗
echo █████╗  ██║   ██║██║     ██████╔╝██║   ██║██║██║     ██║   ██║
echo ██╔══╝  ██║   ██║██║     ██╔══██╗██║   ██║██║██║     ██║   ██║
echo ██║     ╚██████╔╝╚██████╗██║  ██║╚██████╔╝██║╚██████╗╚██████╔╝
echo ╚═╝      ╚═════╝  ╚═════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝ ╚═════╝ ╚═════╝ 
echo -------------------------------------------------------------
echo             📡 Démarrage de ScorpioBot...
echo.

:: Lancer le bot
cd /d "%BAT_DIR%"
python "%BOT_PATH%"

:: Pause en cas d'erreur
echo.
echo 🔴 Fin de l'exécution. Appuie sur une touche pour fermer.
pause >nul
