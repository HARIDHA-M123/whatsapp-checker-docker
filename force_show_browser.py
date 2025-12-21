#!/usr/bin/env python3
"""
Script to force show WhatsApp Web browser window
"""
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def force_show_browser():
    print("=== Force Show WhatsApp Web Browser ===")
    
    try:
        # Chrome profile path
        profile_path = os.path.join(os.getcwd(), 'chrome_profile')
        print(f"Using profile: {profile_path}")
        
        # Chrome options - Force visible browser window
        chrome_options = Options()
        
        # CRITICAL: Make sure headless mode is DISABLED
        # DO NOT add this line: chrome_options.add_argument("--headless")
        
        # Additional options to ensure visibility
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
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--window-position=0,0")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("STARTING CHROME BROWSER - YOU SHOULD SEE A BROWSER WINDOW OPEN!")
        print("LOOK FOR A CHROME WINDOW ON YOUR SCREEN NOW!")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Force window to foreground
        driver.maximize_window()
        driver.set_window_position(0, 0)
        driver.set_window_size(1920, 1080)
        
        # Execute script to remove webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("OPENING WHATSAPP WEB...")
        driver.get('https://web.whatsapp.com')
        
        print("SUCCESS: Browser opened!")
        print(f"Current URL: {driver.current_url}")
        print(f"Page title: {driver.title}")
        
        # Try to find some elements to confirm page loaded
        try:
            elements = driver.find_elements(By.TAG_NAME, "div")
            print(f"Found {len(elements)} div elements")
        except Exception as e:
            print(f"Could not check elements: {e}")
        
        print("\n=== INSTRUCTIONS ===")
        print("1. Check if a Chrome browser window opened on your screen")
        print("2. If you see WhatsApp Web, check if you're logged in")
        print("3. If you see a QR code, scan it with your phone")
        print("4. The browser will stay open for 60 seconds for inspection")
        print("5. After 60 seconds, this script will close the browser")
        
        # Keep browser open for inspection
        print("\nKeeping browser open for 60 seconds...")
        time.sleep(60)
        
        driver.quit()
        print("Browser closed.")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    force_show_browser()