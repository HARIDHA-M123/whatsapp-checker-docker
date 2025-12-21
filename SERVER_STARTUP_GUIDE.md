# Server Startup Guide

This guide explains how to start the Flask and Django servers for the WhatsApp Number Checker application.

## Server Ports

- **Flask Application**: Runs on port 5000
  - URL: http://localhost:5000
- **Django Application**: Runs on port 8000
  - URL: http://localhost:8000

## Starting the Servers

### Option 1: Using Python Scripts (Recommended)

1. **Start only Django server on port 8000**:
   ```bash
   python start_django_server.py
   ```

2. **Start both Flask and Django servers**:
   ```bash
   python start_all_servers.py
   ```

### Option 2: Using Batch Files (Windows)

1. **Start only Django server**:
   - Double-click `start_django.bat`
   - Or run from command line: `start_django.bat`

2. **Start both servers**:
   - Double-click `start_all.bat`
   - Or run from command line: `start_all.bat`

## Manual Commands

### Start Django Server on Port 8000:
```bash
cd whatsapp_django
python manage.py runserver 8000
```

### Start Flask Server on Port 5000:
```bash
python app.py
```

## Stopping the Servers

- Press `CTRL+C` in the terminal/command prompt to stop the servers
- Close the terminal/command prompt windows

## Troubleshooting

1. **Port already in use**:
   - Make sure no other applications are using ports 5000 or 8000
   - You can check with: `netstat -ano | findstr :5000` or `netstat -ano | findstr :8000`

2. **Django not found**:
   - Make sure you have activated the virtual environment
   - Install dependencies: `pip install -r requirements.txt`

3. **Permission issues**:
   - Run the command prompt/terminal as administrator on Windows
   - Make sure you have proper permissions to the project directory