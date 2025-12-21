#!/usr/bin/env python3
"""
Headless WhatsApp Checker
Run WhatsApp Web in background without opening visible browser tabs
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os
import json

def create_headless_driver():
    """Create a headless Chrome driver with persistent session"""
    options = Options()
    
    # Headless mode - runs in background without visible window
    options.add_argument("--headless")
    
    # Performance and stability options
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-plugins")
    options.add_argument("--disable-images")
    options.add_argument("--window-size=1920,1080")
    
    # Suppress notifications and dialogs
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-infobars")
    options.add_argument("--silent")
    options.add_argument("--log-level=3")
    
    # Use persistent profile to avoid repeated QR scanning
    profile_path = os.path.join(os.getcwd(), "chrome_profile")
    if not os.path.exists(profile_path):
        os.makedirs(profile_path)
    
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_argument("--profile-directory=Default")
    
    # Anti-detection measures
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    try:
        driver = webdriver.Chrome(options=options)
        # Further hide automation
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        return driver
    except Exception as e:
        print(f"Error creating headless driver: {e}")
        return None

def initialize_whatsapp_session(driver):
    """Initialize WhatsApp Web session in headless mode"""
    try:
        print("Initializing WhatsApp Web in background...")
        driver.get("https://web.whatsapp.com")
        
        # Wait for page to load
        time.sleep(5)
        
        # Check if already logged in by looking for chat list
        try:
            chat_list = driver.find_element(By.CSS_SELECTOR, '[data-testid="chat-list"]')
            print("✅ Already logged in to WhatsApp Web!")
            return True
        except NoSuchElementException:
            # Check for QR code
            try:
                qr_code = driver.find_element(By.CSS_SELECTOR, '[data-ref]')
                if qr_code:
                    print("❌ QR code detected but cannot be scanned in headless mode")
                    print("💡 Please run the regular setup first to login, then use headless mode")
                    return False
            except NoSuchElementException:
                print("⚠️ Unknown state - assuming logged in")
                return True
                
    except Exception as e:
        print(f"Error initializing WhatsApp session: {e}")
        return False

def check_whatsapp_number(number, driver):
    """Check if a phone number is registered on WhatsApp in headless mode"""
    try:
        print(f"Checking number: {number}")
        
        # Clean the number
        clean_number = number.replace("+", "").replace(" ", "").replace("-", "")
        
        # Navigate directly to chat URL for faster checking
        chat_url = f"https://web.whatsapp.com/send?phone={clean_number}"
        driver.get(chat_url)
        
        # Wait for page to load
        time.sleep(8)
        
        # Check current URL and page content
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        # Method 1: Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp"
        ]
        
        for error in error_indicators:
            if error in page_source:
                print(f"❌ {number} is NOT registered on WhatsApp")
                return False
        
        # Method 2: Look for chat interface elements
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true']",
            "[data-testid='conversation-panel-body']",
            "._3Usvm"  # Message input field class
        ]
        
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements and any(el.is_displayed() for el in elements):
                    print(f"✅ {number} is REGISTERED on WhatsApp")
                    return True
            except:
                continue
        
        # Method 3: URL analysis
        if "send?phone=" in current_url and clean_number in current_url:
            # If still on send URL, check if it should have redirected to chat
            time.sleep(3)
            if driver.current_url == current_url:
                print(f"❌ {number} is NOT registered on WhatsApp (no redirect)")
                return False
            else:
                print(f"✅ {number} is REGISTERED on WhatsApp (redirected to chat)")
                return True
        
        print(f"✅ {number} is REGISTERED on WhatsApp (assumed)")
        return True
        
    except Exception as e:
        print(f"Error checking number {number}: {e}")
        return None

def save_results_to_file(results, filename="whatsapp_results.json"):
    """Save results to a JSON file"""
    try:
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"Results saved to {filename}")
    except Exception as e:
        print(f"Error saving results: {e}")

def main():
    """Main function to demonstrate headless WhatsApp checking"""
    print("=" * 60)
    print("Headless WhatsApp Number Checker")
    print("Running completely in background - no browser windows!")
    print("=" * 60)
    
    # Numbers to check (replace with your numbers)
    numbers_to_check = [
        "+919585914267",  # Your number
        "+1234567890",    # Test number
    ]
    
    # Create headless driver
    driver = create_headless_driver()
    if not driver:
        print("Failed to create headless driver")
        return
    
    results = []
    
    try:
        # Initialize WhatsApp session
        if not initialize_whatsapp_session(driver):
            print("Cannot proceed without login. Run regular setup first.")
            return
        
        print("\nStarting number checks...")
        print("-" * 40)
        
        # Check each number
        for i, number in enumerate(numbers_to_check, 1):
            print(f"\n[{i}/{len(numbers_to_check)}] Processing: {number}")
            
            result = check_whatsapp_number(number, driver)
            results.append({
                "number": number,
                "is_registered": result,
                "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
            })
            
            # Add delay between checks
            time.sleep(3)
        
        # Display results
        print("\n" + "=" * 40)
        print("FINAL RESULTS")
        print("=" * 40)
        for result in results:
            status = "REGISTERED" if result["is_registered"] else "NOT REGISTERED"
            print(f"{result['number']}: {status}")
        
        # Save results to file
        save_results_to_file(results)
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
    finally:
        print("\nClosing headless browser...")
        driver.quit()
        print("Done!")

if __name__ == "__main__":
    main()