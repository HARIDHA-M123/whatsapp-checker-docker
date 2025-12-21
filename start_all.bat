@echo off
echo Starting Both Flask and Django Servers
echo ========================================
echo Flask app will run on: http://localhost:5000
echo Django app will run on: http://localhost:8000
echo Press CTRL+C to stop the servers
echo ----------------------------------------
echo.

echo Starting Flask Server in background...
start "Flask Server" python app.py

timeout /t 3 /nobreak >nul

echo Starting Django Server...
cd /d "whatsapp_django"
python manage.py runserver 8000

pause