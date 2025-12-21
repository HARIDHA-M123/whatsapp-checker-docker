#!/usr/bin/env python3
"""
Script to start both Flask and Django servers on their respective ports
"""

import subprocess
import sys
import os
import threading
import time

def start_flask_server():
    """Start the Flask server on port 5000"""
    print("Starting Flask Server on Port 5000...")
    try:
        # Run Flask app
        subprocess.run([sys.executable, "app.py"], check=True)
    except Exception as e:
        print(f"Error starting Flask server: {e}")

def start_django_server():
    """Start the Django server on port 8000"""
    print("Starting Django Server on Port 8000...")
    try:
        # Change to the whatsapp_django directory and run Django
        os.chdir("whatsapp_django")
        subprocess.run([sys.executable, "manage.py", "runserver", "8000"], check=True)
    except Exception as e:
        print(f"Error starting Django server: {e}")

def main():
    print("=" * 60)
    print("Starting Both Flask and Django Servers")
    print("=" * 60)
    print("Flask app will be available at: http://localhost:5000")
    print("Django app will be available at: http://localhost:8000")
    print("Press CTRL+C to stop both servers")
    print("-" * 60)
    
    try:
        # Start Flask server in a separate thread
        flask_thread = threading.Thread(target=start_flask_server)
        flask_thread.daemon = True
        flask_thread.start()
        
        # Give Flask a moment to start
        time.sleep(2)
        
        # Start Django server in the main thread
        start_django_server()
        
    except KeyboardInterrupt:
        print("\nServers stopped by user")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()