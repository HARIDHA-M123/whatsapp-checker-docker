#!/usr/bin/env python3
"""
Ultra Silent WhatsApp Checker
This script runs WhatsApp Web completely silently in the background with no visual elements
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
import os

def create_ultra_silent_driver():
    """Create an ultra-silent headless driver"""
    options = Options()
    
    # Essential headless arguments
    options.add_argument("--headless=new")  # New headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-plugins")
    options.add_argument("--disable-images")
    options.add_argument("--disable-javascript")  # If possible
    options.add_argument("--disable-background-timer-throttling")
    options.add_argument("--disable-renderer-backgrounding")
    options.add_argument("--disable-backgrounding-occluded-windows")
    
    # Window size
    options.add_argument("--window-size=1920,1080")
    
    # Suppress logging
    options.add_argument("--silent")
    options.add_argument("--log-level=3")
    options.add_argument("--disable-logging")
    options.add_argument("--disable-dev-tools")
    
    # Suppress notifications
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-infobars")
    
    # Use persistent profile
    profile_path = os.path.join(os.getcwd(), "chrome_profile")
    if not os.path.exists(profile_path):
        os.makedirs(profile_path)
    
    options.add_argument(f"--user-data-dir={profile_path}")
    
    # Anti-detection
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    try:
        driver = webdriver.Chrome(options=options)
        # Hide webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        return driver
    except Exception as e:
        print(f"Error creating ultra-silent driver: {e}")
        return None

def ultra_silent_whatsapp_check(phone_number):
    """Check WhatsApp number ultra-silently"""
    print(f"[ULTRA SILENT] Checking {phone_number}...")
    
    # Create ultra-silent driver
    driver = create_ultra_silent_driver()
    if not driver:
        print("[ULTRA SILENT] Failed to create driver")
        return None
    
    try:
        # Load WhatsApp Web
        print("[ULTRA SILENT] Loading WhatsApp Web...")
        driver.get("https://web.whatsapp.com")
        
        # Wait for initialization (silently)
        time.sleep(3)
        
        # Check if logged in
        try:
            chat_list = driver.find_element(By.CSS_SELECTOR, '[data-testid="chat-list"]')
            print("[ULTRA SILENT] Already logged in")
            
            # Check number
            clean_number = phone_number.replace("+", "").replace(" ", "").replace("-", "")
            driver.get(f"https://web.whatsapp.com/send?phone={clean_number}")
            time.sleep(3)
            
            # Check result silently
            try:
                msg_input = driver.find_element(By.CSS_SELECTOR, "[contenteditable='true']")
                if msg_input.is_displayed():
                    result = True
                else:
                    result = False
            except NoSuchElementException:
                page_source = driver.page_source.lower()
                if "not on whatsapp" in page_source or "invalid" in page_source:
                    result = False
                else:
                    result = True
            
            print(f"[ULTRA SILENT] Result for {phone_number}: {'REGISTERED' if result else 'NOT REGISTERED'}")
            return result
            
        except NoSuchElementException:
            print("[ULTRA SILENT] Not logged in - QR code required")
            return None
    
    except Exception as e:
        print(f"[ULTRA SILENT] Error: {e}")
        return None
    
    finally:
        driver.quit()
        print("[ULTRA SILENT] Driver closed")

if __name__ == "__main__":
    print("=" * 50)
    print("ULTRA SILENT WHATSAPP CHECKER")
    print("This runs completely silently with no windows")
    print("=" * 50)
    
    # Test with a number
    test_number = "+1234567890"  # Replace with actual number
    result = ultra_silent_whatsapp_check(test_number)
    
    if result is True:
        print(f"\n✅ {test_number} is REGISTERED on WhatsApp")
    elif result is False:
        print(f"\n❌ {test_number} is NOT registered on WhatsApp")
    else:
        print(f"\n⚠️  Could not determine status for {test_number}")
    
    print("\n✅ Ultra silent check completed!")