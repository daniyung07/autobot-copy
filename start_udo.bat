@echo off
title Udo Bot - Crash Recovery Auto-Restarter
color 0A

echo ===================================================
echo     UDO BOT CRASH RECOVERY SYSTEM ACTIVE
echo ===================================================
echo If the bot crashes, it will automatically restart.
echo To completely stop the bot, press Ctrl+C and type 'Y'
echo ===================================================
echo.

:loop
"C:\Users\HP PAVILION\AppData\Local\Programs\Python\Python314\python.exe" "D:\PycharmProjects\autobot - Copy\main.py"

echo.
echo [WARNING] BOT STOPPED OR CRASHED!
echo Restarting Udo in 5 seconds... (Press Ctrl+C to stop completely)
timeout /t 5

goto loop
