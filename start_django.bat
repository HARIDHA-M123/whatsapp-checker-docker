@echo off
cls
echo ====================================================
echo STARTING DJANGO SERVER ON PORT 8000
echo ====================================================
echo Current directory: %CD%
echo.

REM Check if we're in the right directory
if not exist "whatsapp_django" (
    echo ERROR: whatsapp_django directory not found!
    echo Please run this script from the main project directory.
    echo.
    pause
    exit /b 1
)

echo Changing to whatsapp_django directory...
cd /d "whatsapp_django"

echo.
echo Current directory: %CD%
echo.

REM Check if manage.py exists
if not exist "manage.py" (
    echo ERROR: manage.py not found!
    echo Please make sure you're in the correct directory.
    echo.
    pause
    exit /b 1
)

echo Starting Django development server...
echo Server will be available at: http://localhost:8000
echo Press CTRL+C to stop the server
echo ====================================================
echo.

REM Start the Django server on port 8000
python manage.py runserver 8000

echo.
echo Server stopped.
pause