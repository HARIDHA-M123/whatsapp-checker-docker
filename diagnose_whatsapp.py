#!/usr/bin/env python3
"""
Diagnostic script to check WhatsApp Web browser opening issue
"""
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def diagnose_whatsapp():
    print("=== WhatsApp Web Browser Opening Diagnostic ===")
    
    try:
        # Check if chrome_profile directory exists
        profile_path = os.path.join(os.getcwd(), 'chrome_profile')
        print(f"1. Checking Chrome profile path: {profile_path}")
        
        if os.path.exists(profile_path):
            print("   ✓ Chrome profile directory exists")
            # Count items in profile directory
            items = os.listdir(profile_path)
            print(f"   ✓ Found {len(items)} items in profile directory")
            
            # Check if WhatsApp directory exists
            whatsapp_path = os.path.join(profile_path, 'WhatsApp')
            if os.path.exists(whatsapp_path):
                print("   ✓ WhatsApp session directory exists")
            else:
                print("   ⚠ WhatsApp session directory NOT found")
        else:
            print("   ✗ Chrome profile directory does NOT exist")
            return
        
        # Chrome options - SHOW browser window
        print("\n2. Setting up Chrome options...")
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--no-default-browser-check')
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-automation")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        print("3. Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("4. Starting Chrome browser with existing session...")
        print("   If the browser opens, you should see it on your screen now!")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Execute script to remove webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("5. Opening WhatsApp Web...")
        driver.get('https://web.whatsapp.com')
        
        print("6. Browser opened successfully!")
        print("   Current URL:", driver.current_url)
        print("   Page title:", driver.title)
        
        # Wait to see if session loads
        print("7. Waiting 30 seconds for session to load...")
        time.sleep(30)
        
        print("8. Current URL after waiting:", driver.current_url)
        
        # Check if logged in
        if "web.whatsapp.com" in driver.current_url:
            if "chat" in driver.current_url.lower():
                print("   ✓ SUCCESS: Already logged in to WhatsApp Web!")
            else:
                print("   ⚠ WhatsApp Web loaded but not logged in")
                print("   You may need to scan the QR code that should be visible now")
        else:
            print("   ✗ Not on WhatsApp Web page")
        
        print("9. Keeping browser open for 10 seconds for inspection...")
        time.sleep(10)
        
        driver.quit()
        print("10. Browser closed.")
        
        print("\n=== Diagnostic Complete ===")
        print("If you didn't see the browser window, there might be an issue with:")
        print("1. Your system's display settings")
        print("2. Chrome installation")
        print("3. Selenium/WebDriver configuration")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    diagnose_whatsapp()