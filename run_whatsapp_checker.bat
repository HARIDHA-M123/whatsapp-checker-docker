@echo off
title WhatsApp Checker
echo ========================================
echo WhatsApp Registration Checker
echo ========================================
echo.
echo This script will check if a phone number is registered on WhatsApp.
echo A Chrome browser window will open during the check.
echo Please watch for the browser window and scan QR code if needed.
echo.
pause
cd /d "c:\Users\harid\OneDrive\Desktop\num (4)\num"
call .venv\Scripts\activate
python whatsapp_checker_with_feedback.py
echo.
echo Script completed. Press any key to exit.
pause