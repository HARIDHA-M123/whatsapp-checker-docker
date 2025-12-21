#!/usr/bin/env python3
"""
Fixed WhatsApp checker with improved browser handling
"""
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import re
import os

def check_whatsapp_registration_fixed(number):
    '''
    Fixed version of WhatsApp registration check with improved browser handling
    '''
    print(f'Checking WhatsApp registration for: {number}')
    
    try:
        # Clean and format the number
        clean_number = re.sub(r'[^\d+]', '', number)
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]  # Remove + for URL
        
        print(f'Cleaned number: {clean_number}')
        
        # Chrome profile path
        profile_path = os.path.join(os.getcwd(), 'chrome_profile')
        os.makedirs(profile_path, exist_ok=True)
        
        # Chrome options - Make sure browser is visible
        chrome_options = Options()
        # REMOVE headless mode to show browser window
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--silent")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--disable-popup-blocking')
        chrome_options.add_argument('--disable-infobars')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--no-default-browser-check')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-images')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument("--start-maximized")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Setting up Chrome driver with webdriver-manager...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Go to WhatsApp Web compose URL
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f'Opening compose URL: {compose_url}')
        
        driver.get(compose_url)
        
        # Wait for page to load - increased time for better detection
        print("Waiting for WhatsApp Web to load...")
        time.sleep(15)
        
        # Check current URL and page content
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        print(f"Current URL: {current_url}")
        
        # Method 1: Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp"
        ]
        
        for error in error_indicators:
            if error in page_source:
                print(f'Number NOT registered on WhatsApp (found error: {error})')
                driver.quit()
                return False
        
        # Method 2: Look for chat interface elements
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true'][data-tab]",
            "[data-testid='conversation-panel-body']",
            "._3Usvm",  # Message input field class
            "[data-testid='chat']",
            "[data-testid='conversation-compose-box-input']"
        ]
        
        found_chat = False
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements and any(el.is_displayed() for el in elements):
                    print(f'Number IS registered on WhatsApp (found chat interface: {selector})')
                    found_chat = True
                    break
            except:
                continue
        
        if found_chat:
            driver.quit()
            return True
        
        # Method 3: URL analysis
        if "send?phone=" in current_url and clean_number in current_url:
            # If still on send URL, check if it should have redirected to chat
            print("Waiting a bit more to see if it redirects...")
            time.sleep(5)
            if driver.current_url == current_url:
                # Check for any chat-like elements one more time
                try:
                    chat_elements = driver.find_elements(By.XPATH, "//*[contains(@class, 'copyable-text') or contains(@data-testid, 'msg')]")
                    if chat_elements:
                        print(f'Number IS registered on WhatsApp (found message elements)')
                        driver.quit()
                        return True
                except:
                    pass
                
                print(f'Number NOT registered on WhatsApp (no redirect and no chat elements)')
                driver.quit()
                return False
            else:
                print(f'Number IS registered on WhatsApp (redirected to chat)')
                driver.quit()
                return True
        
        # Final check
        try:
            page_text = driver.find_element(By.TAG_NAME, "body").text.lower()
            chat_keywords = ["message", "chat", "whatsapp", "send", "type"]
            chat_matches = sum(1 for keyword in chat_keywords if keyword in page_text)
            
            if chat_matches >= 3:
                print(f'Number IS registered on WhatsApp (chat interface detected by content)')
                driver.quit()
                return True
        except:
            pass
        
        print(f'Number NOT registered on WhatsApp (no clear indicators)')
        driver.quit()
        return False
        
    except Exception as e:
        print(f'WebDriver error: {str(e)}')
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    # Test the function
    test_number = input("Enter a phone number to test (with country code): ")
    if test_number:
        result = check_whatsapp_registration_fixed(test_number)
        print(f"Result: {'REGISTERED' if result else 'NOT REGISTERED'}")