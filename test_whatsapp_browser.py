#!/usr/bin/env python3
"""
Test script to verify WhatsApp browser opens correctly
"""
import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_whatsapp_browser():
    """
    Test function to open WhatsApp Web and verify browser opens
    """
    print("Testing WhatsApp browser opening...")
    
    try:
        # Chrome options - SHOW browser window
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
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--no-default-browser-check')
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-automation")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Execute script to remove webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        # Go to WhatsApp Web
        print("Opening WhatsApp Web...")
        driver.get('https://web.whatsapp.com')
        
        print("Browser should now be visible. Waiting 30 seconds for you to scan QR code if needed...")
        time.sleep(30)
        
        # Check current URL
        current_url = driver.current_url
        print(f"Current URL: {current_url}")
        
        # Check if we're on WhatsApp Web
        if "web.whatsapp.com" in current_url:
            print("SUCCESS: WhatsApp Web opened correctly!")
            
            # Try to find some elements
            try:
                elements = driver.find_elements(By.TAG_NAME, "div")
                print(f"Found {len(elements)} div elements on the page")
                
                # Look for sidebar
                sidebar_elements = driver.find_elements(By.XPATH, "//div[@data-testid='chat-list']")
                if sidebar_elements:
                    print("SUCCESS: Found WhatsApp chat list sidebar")
                else:
                    print("INFO: Chat list sidebar not found yet (may need to scan QR code)")
                    
            except Exception as e:
                print(f"INFO: Could not check elements: {e}")
        else:
            print("WARNING: Not on WhatsApp Web page")
        
        print("Test completed. Browser will remain open for 10 seconds for inspection...")
        time.sleep(10)
        
        driver.quit()
        print("Browser closed.")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_whatsapp_browser()