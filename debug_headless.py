#!/usr/bin/env python3
"""
Debug Headless Mode
This script will help us verify if headless mode is working correctly
"""

from whatsapp_session_manager import WhatsAppSessionManager
from selenium.webdriver.chrome.options import Options
import time

def debug_headless_options():
    """Debug headless options"""
    print("Debugging headless options...")
    
    # Create session manager
    session_manager = WhatsAppSessionManager("debug_session")
    
    # Create headless driver
    print("Creating headless driver...")
    driver = session_manager.create_driver(headless=True)
    
    if driver:
        print("✅ Headless driver created successfully")
        
        # Check if headless mode is actually enabled
        options = driver.capabilities
        print(f"Browser name: {options.get('browserName', 'Unknown')}")
        print(f"Browser version: {options.get('browserVersion', 'Unknown')}")
        
        # Close driver
        driver.quit()
        print("✅ Driver closed")
    else:
        print("❌ Failed to create headless driver")
        
        # Let's manually check options
        print("\nManually checking options...")
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        
        print("Manual options created with headless flag")

def check_chrome_options():
    """Check what Chrome options are being used"""
    print("\nChecking Chrome options...")
    
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # Print all arguments
    print("Chrome arguments:")
    for arg in options.arguments:
        print(f"  {arg}")

if __name__ == "__main__":
    print("=" * 50)
    print("DEBUG HEADLESS MODE")
    print("=" * 50)
    
    debug_headless_options()
    check_chrome_options()
    
    print("\n✅ Debug completed")