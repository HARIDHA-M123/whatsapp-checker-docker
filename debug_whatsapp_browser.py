#!/usr/bin/env python3
"""
Debug script to test WhatsApp Web browser opening
"""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

def test_whatsapp_browser():
    print("Testing WhatsApp Web browser opening...")
    
    try:
        # Create profile directory
        profile_path = os.path.join(os.getcwd(), 'chrome_profile')
        os.makedirs(profile_path, exist_ok=True)
        print(f"Using profile path: {profile_path}")
        
        # Chrome options - Make browser visible
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1280,800")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--disable-extensions')
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        print("Opening WhatsApp Web...")
        driver.get("https://web.whatsapp.com")
        
        print("Waiting for page to load...")
        time.sleep(10)
        
        title = driver.title
        print(f"Page title: {title}")
        
        current_url = driver.current_url
        print(f"Current URL: {current_url}")
        
        if "WhatsApp" in title:
            print("SUCCESS: WhatsApp Web opened correctly!")
            print("Browser should be visible on your screen.")
            print("Press Enter to close the browser...")
            input()
        else:
            print("WARNING: Page title doesn't contain 'WhatsApp'")
            print("Press Enter to close the browser...")
            input()
            
        driver.quit()
        return True
        
    except Exception as e:
        print(f"ERROR: Browser test failed with exception: {e}")
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    result = test_whatsapp_browser()
    print(f"Test completed with result: {result}")