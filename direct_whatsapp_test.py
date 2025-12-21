#!/usr/bin/env python
"""
Direct test to open WhatsApp Web browser
"""

import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def direct_whatsapp_test(number="+919585914263"):
    """
    Directly test opening WhatsApp Web browser
    """
    print(f"Directly testing WhatsApp Web for number: {number}")
    
    try:
        # Use webdriver-manager to automatically download and manage ChromeDriver
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service
        
        # Chrome profile path
        profile_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chrome_profile')
        os.makedirs(profile_path, exist_ok=True)
        
        print(f"Using profile path: {profile_path}")
        
        # Chrome options - Make sure browser is visible
        chrome_options = Options()
        # REMOVE headless mode to show browser window
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Clean and format the number
        clean_number = ''.join(c for c in number if c.isdigit() or c == '+')
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]
        
        # Go to WhatsApp Web compose URL
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f"Opening WhatsApp Web URL: {compose_url}")
        
        driver.get(compose_url)
        
        print("Browser should now be visible on your screen.")
        print("Waiting for page to load...")
        
        # Wait for page to load and give user time to see it
        for i in range(15):
            print(f"Waiting... {i+1}/15 seconds")
            time.sleep(1)
            
            # Try to get some information about the page
            try:
                current_url = driver.current_url
                print(f"Current URL: {current_url}")
                break
            except:
                pass
        
        print("Test completed. Browser should be visible.")
        print("Press Enter to close the browser...")
        input()
        
        driver.quit()
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to open WhatsApp Web: {e}")
        import traceback
        traceback.print_exc()
        
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    # You can pass a number as command line argument
    test_number = "+919585914263"  # Default test number
    if len(sys.argv) > 1:
        test_number = sys.argv[1]
    
    print("Starting direct WhatsApp Web test...")
    result = direct_whatsapp_test(test_number)
    print(f"Test result: {result}")