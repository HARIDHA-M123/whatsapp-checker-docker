#!/usr/bin/env python3
"""
Script to start the Django server on port 8000
"""

import subprocess
import sys
import os

def start_django_server():
    """Start the Django server on port 8000"""
    print("=" * 60)
    print("Starting Django Server on Port 8000")
    print("=" * 60)
    
    try:
        # Change to the whatsapp_django directory
        os.chdir("whatsapp_django")
        print(f"Changed directory to: {os.getcwd()}")
        
        # Run the Django server on port 8000
        print("Starting Django development server...")
        print("Server will be available at: http://localhost:8000")
        print("Press CTRL+C to stop the server")
        print("-" * 60)
        
        # Run the command
        subprocess.run([sys.executable, "manage.py", "runserver", "8000"], check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"Error starting Django server: {e}")
        return False
    except FileNotFoundError:
        print("Error: Could not find manage.py or Django is not installed properly")
        return False
    except KeyboardInterrupt:
        print("\nServer stopped by user")
        return True
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False

if __name__ == "__main__":
    start_django_server()