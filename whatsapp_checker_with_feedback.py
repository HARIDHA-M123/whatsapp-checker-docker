#!/usr/bin/env python3
"""
WhatsApp Checker with Visual Feedback
This script provides clear visual feedback when checking WhatsApp registration
"""
import time
import re
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import tkinter as tk
from tkinter import messagebox

def show_notification(title, message):
    """Show a desktop notification"""
    try:
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        messagebox.showinfo(title, message)
        root.destroy()
    except:
        print(f"NOTIFICATION: {title} - {message}")

def check_whatsapp_with_feedback(number):
    """
    Check WhatsApp registration with clear visual feedback
    """
    print("=" * 60)
    print("WHATSAPP REGISTRATION CHECKER WITH VISUAL FEEDBACK")
    print("=" * 60)
    print(f"Checking number: {number}")
    print("")
    
    try:
        # Clean and format the number
        clean_number = re.sub(r'[^\d+]', '', number)
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]
        
        print(f"Cleaned number: {clean_number}")
        
        # Show notification that process is starting
        show_notification("WhatsApp Checker", f"Starting check for {number}\nBrowser will open shortly!")
        
        # Chrome profile path
        profile_path = os.path.join(os.getcwd(), 'chrome_profile')
        print(f"Using Chrome profile: {profile_path}")
        
        # Chrome options - Ensure browser is visible
        chrome_options = Options()
        # CRITICAL: DO NOT use headless mode
        # chrome_options.add_argument("--headless")  # This line is commented out
        
        # Force browser to be visible and in foreground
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
        
        print("STARTING CHROME BROWSER - LOOK FOR THE CHROME WINDOW!")
        print("THE BROWSER WINDOW SHOULD APPEAR ON YOUR SCREEN NOW!")
        print("")
        show_notification("WhatsApp Checker", "Browser is opening!\nLook for the Chrome window on your screen.")
        
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Force window to foreground
        driver.maximize_window()
        driver.set_window_position(0, 0)
        driver.set_window_size(1920, 1080)
        
        # Execute script to remove webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("✓ Browser opened successfully!")
        print(f"Browser title: {driver.title}")
        print("")
        
        # First, go to WhatsApp Web to ensure session is loaded
        print("Loading WhatsApp Web homepage...")
        driver.get('https://web.whatsapp.com')
        
        print("Waiting 15 seconds for WhatsApp Web to load...")
        time.sleep(15)
        
        current_url = driver.current_url
        print(f"Current URL: {current_url}")
        
        # Check if already logged in
        if "web.whatsapp.com" in current_url and "chat" in current_url.lower():
            print("✓ Already logged in to WhatsApp Web!")
        else:
            print("⚠ Not logged in yet. If you see a QR code, please scan it with your phone.")
            show_notification("WhatsApp Checker", "Please scan the QR code if visible!")
            print("Waiting 30 seconds for possible QR code scan...")
            time.sleep(30)
        
        # Now go to the specific number
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f"Opening compose URL: {compose_url}")
        driver.get(compose_url)
        
        print("Waiting 20 seconds for page to load...")
        time.sleep(20)
        
        # Check current URL and page content
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        print(f"Current URL: {current_url}")
        print(f"Page title: {driver.title}")
        
        # Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp",
            "unable to find contact"
        ]
        
        print("Checking for error messages...")
        for error in error_indicators:
            if error in page_source:
                print(f"✗ Number NOT registered on WhatsApp (found error: {error})")
                show_notification("WhatsApp Checker", f"Result: {number} is NOT registered on WhatsApp")
                driver.quit()
                return False
        
        # Look for chat interface elements
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true'][data-tab]",
            "[data-testid='conversation-panel-body']",
            "[data-testid='send']"
        ]
        
        print("Checking for chat interface elements...")
        found_chat = False
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    print(f"✓ Number IS registered on WhatsApp (found chat interface: {selector})")
                    found_chat = True
                    break
                else:
                    print(f"  No elements found for: {selector}")
            except Exception as e:
                print(f"  Error checking {selector}: {e}")
                continue
        
        if found_chat:
            show_notification("WhatsApp Checker", f"Result: {number} IS registered on WhatsApp")
            driver.quit()
            return True
        
        # If we're still on the same URL, it might be an error
        if "send?phone=" in current_url and clean_number in current_url:
            print("Number might NOT be registered (no redirect occurred)")
            show_notification("WhatsApp Checker", f"Result: {number} is NOT registered on WhatsApp")
            driver.quit()
            return False
        else:
            print("✓ Number IS registered (redirected to chat)")
            show_notification("WhatsApp Checker", f"Result: {number} IS registered on WhatsApp")
            driver.quit()
            return True
            
    except Exception as e:
        print(f"ERROR: {str(e)}")
        show_notification("WhatsApp Checker", f"Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    print("WhatsApp Checker with Visual Feedback")
    print("=" * 40)
    
    # Get phone number from user
    number = input("Enter phone number to check (with country code): ").strip()
    
    if number:
        result = check_whatsapp_with_feedback(number)
        print("")
        print("=" * 40)
        print(f"FINAL RESULT: {'REGISTERED' if result else 'NOT REGISTERED'} on WhatsApp")
        print("=" * 40)
        
        # Show final notification
        show_notification("WhatsApp Checker - Final Result", 
                         f"Number: {number}\nStatus: {'REGISTERED' if result else 'NOT REGISTERED'} on WhatsApp")
    else:
        print("No number provided")
        show_notification("WhatsApp Checker", "No number provided")