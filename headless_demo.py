#!/usr/bin/env python3
"""
Headless WhatsApp Checker Demo
This script demonstrates how to run WhatsApp Web in the background without opening visible browser tabs.
"""

from whatsapp_session_manager import WhatsAppSessionManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def run_headless_whatsapp_check():
    """Demonstrate running WhatsApp in headless mode"""
    print("=" * 60)
    print("Headless WhatsApp Web Demo")
    print("Running WhatsApp completely in background - no visible browser!")
    print("=" * 60)
    
    # Create session manager with headless mode
    session_manager = WhatsAppSessionManager("headless_demo")
    
    # Create headless driver
    print("Starting headless Chrome browser...")
    driver = session_manager.create_driver(headless=True)
    
    if not driver:
        print("❌ Failed to create headless driver")
        return
    
    try:
        print("✅ Headless browser started successfully")
        print("Loading WhatsApp Web in background...")
        
        # Load WhatsApp Web
        driver.get("https://web.whatsapp.com")
        
        # Wait for initialization
        time.sleep(5)
        
        # Check if already logged in
        try:
            chat_list = driver.find_element(By.CSS_SELECTOR, '[data-testid="chat-list"]')
            print("✅ Already logged in to WhatsApp Web!")
            print("WhatsApp is running silently in the background")
            
            # Demonstrate checking a number
            print("\nChecking a phone number in background...")
            test_number = "+1234567890"  # Example number
            clean_number = test_number.replace("+", "").replace(" ", "").replace("-", "")
            
            # Navigate to chat URL
            driver.get(f"https://web.whatsapp.com/send?phone={clean_number}")
            time.sleep(5)
            
            # Check if chat interface loads
            try:
                msg_input = driver.find_element(By.CSS_SELECTOR, "[contenteditable='true']")
                if msg_input.is_displayed():
                    print(f"✅ Number {test_number} is REGISTERED on WhatsApp")
                else:
                    print(f"❌ Number {test_number} is NOT registered on WhatsApp")
            except NoSuchElementException:
                # Check for error messages
                page_source = driver.page_source.lower()
                if "not on whatsapp" in page_source or "invalid" in page_source:
                    print(f"❌ Number {test_number} is NOT registered on WhatsApp")
                else:
                    print(f"✅ Number {test_number} appears to be REGISTERED")
                    
        except NoSuchElementException:
            print("⚠️  Not logged in - QR code required")
            print("💡 For headless mode, you need to login first using regular mode")
            print("   Run 'setup_login.py' first to save your login, then use headless mode")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        # Close the driver
        print("\nClosing headless browser...")
        driver.quit()
        print("✅ Headless session completed!")

def show_headless_instructions():
    """Show instructions for using headless mode"""
    print("\n" + "=" * 60)
    print("INSTRUCTIONS FOR HEADLESS MODE")
    print("=" * 60)
    print("1. First, set up your WhatsApp login using the regular setup:")
    print("   python setup_login.py")
    print()
    print("2. After scanning the QR code, your session will be saved")
    print()
    print("3. Then you can run WhatsApp in headless mode:")
    print("   python headless_demo.py")
    print()
    print("Benefits of headless mode:")
    print("✅ No visible browser windows")
    print("✅ Runs completely in background")
    print("✅ Saves system resources")
    print("✅ No UI interference")
    print("✅ Perfect for automated scripts")

if __name__ == "__main__":
    run_headless_whatsapp_check()
    show_headless_instructions()