#!/usr/bin/env python
"""
Test script to verify browser opens correctly
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_browser_open():
    """
    Test if Chrome browser opens correctly
    """
    print("Testing Chrome browser opening...")
    
    try:
        # Chrome profile path
        profile_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chrome_profile')
        os.makedirs(profile_path, exist_ok=True)
        
        # Chrome options
        chrome_options = Options()
        # Remove headless mode to show browser window
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--disable-extensions')
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(options=chrome_options)
        driver.maximize_window()
        
        print("Opening Google...")
        driver.get("https://www.google.com")
        
        # Wait for page to load
        time.sleep(5)
        
        title = driver.title
        print(f"Page title: {title}")
        
        if "Google" in title:
            print("SUCCESS: Browser opened correctly!")
            print("Browser should be visible on your screen.")
            print("Press Enter to close the browser...")
            input()
            driver.quit()
            return True
        else:
            print("ERROR: Page title doesn't match expected value")
            driver.quit()
            return False
        
    except Exception as e:
        print(f"ERROR: Browser test failed with exception: {e}")
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    result = test_browser_open()
    print(f"Test result: {result}")