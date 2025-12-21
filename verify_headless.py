#!/usr/bin/env python3
"""
Headless Mode Verification
This script verifies that headless mode is working correctly
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_headless_mode():
    """Test if headless mode works correctly"""
    print("Testing headless mode...")
    print("If this works correctly, NO BROWSER WINDOW should appear")
    print("You have 10 seconds to check if any browser window opens...")
    print()
    
    # Create headless options
    options = Options()
    options.add_argument("--headless")  # This should prevent window from appearing
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    try:
        # Create driver
        print("Creating headless driver...")
        driver = webdriver.Chrome(options=options)
        print("✅ Driver created successfully")
        print("⏳ Waiting 10 seconds - CHECK if any browser window appears...")
        
        # Wait to see if window appears
        time.sleep(10)
        
        # Simple test
        print("Loading a simple page...")
        driver.get("https://httpbin.org/user-agent")
        print("Page loaded successfully")
        print("Page title:", driver.title)
        
        # Close driver
        driver.quit()
        print("✅ Driver closed successfully")
        
        print("\n" + "="*50)
        print("HEADLESS MODE TEST RESULTS:")
        print("="*50)
        print("✅ If NO browser window appeared during this test,")
        print("   then headless mode is working correctly!")
        print("✅ You can now use headless mode in your WhatsApp scripts")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_headless_mode()