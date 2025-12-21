#!/usr/bin/env python3
"""
Simple WhatsApp checker for testing purposes
"""
import time
import re
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def check_whatsapp_simple(number):
    """
    Simple WhatsApp checker that shows the browser window
    """
    print(f"Checking WhatsApp registration for: {number}")
    
    try:
        # Clean and format the number
        clean_number = re.sub(r'[^\d+]', '', number)
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]
        
        print(f"Cleaned number: {clean_number}")
        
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
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Go to WhatsApp Web compose URL
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f"Opening compose URL: {compose_url}")
        
        driver.get(compose_url)
        
        # Wait for page to load
        print("Waiting for WhatsApp Web to load (30 seconds)...")
        time.sleep(30)
        
        # Check current URL and page content
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        print(f"Current URL: {current_url}")
        
        # Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp"
        ]
        
        for error in error_indicators:
            if error in page_source:
                print(f"Number NOT registered on WhatsApp (found error: {error})")
                driver.quit()
                return False
        
        # Look for chat interface elements
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true'][data-tab]",
            "[data-testid='conversation-panel-body']"
        ]
        
        found_chat = False
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    print(f"Number IS registered on WhatsApp (found chat interface: {selector})")
                    found_chat = True
                    break
            except Exception as e:
                print(f"Error checking for {selector}: {e}")
                continue
        
        if found_chat:
            driver.quit()
            return True
        
        # If we're still on the same URL, it might be an error
        if "send?phone=" in current_url and clean_number in current_url:
            print("Number might NOT be registered (no redirect occurred)")
            driver.quit()
            return False
        else:
            print("Number IS registered (redirected to chat)")
            driver.quit()
            return True
            
    except Exception as e:
        print(f"WebDriver error: {str(e)}")
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    # Test with a known number (replace with your own test number)
    test_number = input("Enter phone number to test (with country code): ")
    if test_number:
        result = check_whatsapp_simple(test_number)
        print(f"\nResult: {'REGISTERED' if result else 'NOT REGISTERED'} on WhatsApp")
    else:
        print("No number provided")