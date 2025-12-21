from flask import Flask, render_template, request, jsonify
import threading
import time
from datetime import datetime
import os

app = Flask(__name__)

# Integrated WhatsApp checking functionality
def check_whatsapp_registration_integrated(number, driver=None):
    """
    Integrated WhatsApp registration checker
    Uses the EXISTING Chrome browser session to avoid repeated logins
    """
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.common.exceptions import TimeoutException, NoSuchElementException
        
        # Try to connect to existing Chrome instance first
        try:
            # Connect to existing Chrome browser on debug port
            options = Options()
            options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
            driver = webdriver.Chrome(options=options)
            print(f"[DEBUG] Connected to existing Chrome browser")
            
        except Exception as e:
            print(f"[DEBUG] Could not connect to existing browser, creating new one: {e}")
            
            # Create new Chrome driver with persistent profile (fallback)
            options = Options()
            profile_dir = os.path.join(os.getcwd(), "chrome_profile")
            
            # Ensure profile directory exists
            if not os.path.exists(profile_dir):
                os.makedirs(profile_dir)
            
            # Use same options as before but add remote debugging
            options.add_argument(f"--user-data-dir={profile_dir}")
            options.add_argument("--profile-directory=WhatsApp")
            options.add_argument("--remote-debugging-port=9222")
            options.add_argument("--no-first-run")
            options.add_argument("--disable-default-apps")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            
            driver = webdriver.Chrome(options=options)
            print(f"[DEBUG] Created new Chrome instance with debugging port")
        
        # Check if WhatsApp Web is already loaded, if not navigate to it
        current_url = driver.current_url
        if "web.whatsapp.com" not in current_url:
            print(f"[DEBUG] Navigating to WhatsApp Web from: {current_url}")
            driver.get("https://web.whatsapp.com")
        else:
            print(f"[DEBUG] Already on WhatsApp Web")
        
        wait = WebDriverWait(driver, 20)
        
        # Quick check if already logged in
        try:
            # Look for chat list (means logged in)
            chat_list = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="chat-list"]')))
            print(f"[DEBUG] WhatsApp Web is ready - logged in")
        except TimeoutException:
            # Check if login is required
            try:
                # Look for QR code or login elements
                login_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'Link a device') or contains(text(), 'Scan QR') or @data-ref]")
                if login_elements:
                    driver.quit()
                    return {"error": "WhatsApp Web requires login. Please login manually in your browser first, then try again."}
                else:
                    driver.quit()
                    return {"error": "WhatsApp Web not responding. Please refresh the page and try again."}
            except:
                driver.quit()
                return {"error": "Failed to load WhatsApp Web. Please check your internet connection."}
        
        # Check registration
        try:
            print(f"[DEBUG] Starting registration check for {number}")
            
            # Open new chat - try multiple selectors
            new_chat = None
            selectors_to_try = [
                '[data-testid="new-chat-plus"]',
                '[title="New chat"]',
                '[aria-label="New chat"]'
            ]
            
            for selector in selectors_to_try:
                try:
                    new_chat = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                    break
                except:
                    continue
            
            if not new_chat:
                driver.quit()
                return {"error": "Could not find new chat button"}
            
            new_chat.click()
            time.sleep(3)
            print(f"[DEBUG] Clicked new chat button")
            
            # Click new contact - try multiple selectors
            new_contact = None
            contact_selectors = [
                '[data-testid="new-contact"]',
                'div[title="New contact"]',
                'div[aria-label="New contact"]'
            ]
            
            for selector in contact_selectors:
                try:
                    new_contact = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                    break
                except:
                    continue
            
            if not new_contact:
                driver.quit()
                return {"error": "Could not find new contact option"}
            
            new_contact.click()
            time.sleep(3)
            print(f"[DEBUG] Clicked new contact option")
            
            # Enter number - try multiple selectors
            phone_input = None
            input_selectors = [
                'input[type="tel"]',
                'input[data-testid="phone-number-input"]',
                'input[placeholder*="phone"]'
            ]
            
            for selector in input_selectors:
                try:
                    phone_input = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                    break
                except:
                    continue
            
            if not phone_input:
                driver.quit()
                return {"error": "Could not find phone input field"}
            
            phone_input.clear()
            phone_input.send_keys(number)
            time.sleep(4)  # Wait for validation
            print(f"[DEBUG] Entered phone number: {number}")
            
            # Check if number is valid/registered
            result = False
            
            # Method 1: Check if next/forward button is enabled
            try:
                next_btn = driver.find_element(By.CSS_SELECTOR, '[data-testid="forward-btn"]')
                if next_btn.is_enabled():
                    result = True
                    print(f"[DEBUG] Method 1: Forward button enabled - number appears registered")
            except:
                print(f"[DEBUG] Method 1: Could not find forward button")
            
            # Method 2: Check for error messages
            try:
                error_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'Phone number shared via url is invalid') or contains(text(), 'not registered') or contains(text(), 'invalid')]")
                if error_elements:
                    result = False
                    print(f"[DEBUG] Method 2: Found error message - number not registered")
            except:
                pass
            
            # Method 3: Check if we can proceed to next step
            try:
                proceed_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'Next') or contains(text(), 'Continue')]") 
                if proceed_elements and any(elem.is_enabled() for elem in proceed_elements):
                    result = True
                    print(f"[DEBUG] Method 3: Found enabled proceed button - number appears registered")
            except:
                pass
            
            print(f"[DEBUG] Final result for {number}: {'REGISTERED' if result else 'NOT REGISTERED'}")
            
            # Close dialog
            try:
                close_selectors = [
                    '[data-testid="x"]',
                    '[aria-label="Close"]',
                    '.close',
                    '[title="Close"]'
                ]
                
                for selector in close_selectors:
                    try:
                        close_btn = driver.find_element(By.CSS_SELECTOR, selector)
                        close_btn.click()
                        break
                    except:
                        continue
            except:
                pass
                
            driver.quit()
            return {"registered": result, "number": number}
            
        except Exception as e:
            print(f"[ERROR] Registration check failed: {e}")
            try:
                driver.quit()
            except:
                pass
            return {"error": f"Registration check failed: {str(e)}"}
            
    except Exception as e:
        print(f"[ERROR] WhatsApp checker failed: {e}")
        return {"error": f"WhatsApp checker failed: {str(e)}"}

# Flask routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check_number():
    number = request.form.get('number')
    if not number:
        return jsonify({"error": "No number provided"})
    
    # Ensure number starts with +
    if not number.startswith('+'):
        number = '+' + number
    
    result = check_whatsapp_registration_integrated(number)
    return jsonify(result)

if __name__ == '__main__':
    print("=" * 60)
    print("Starting Flask Application")
    print("=" * 60)
    print("Flask app will run on: http://localhost:5000")
    print("Django app should run on: http://localhost:8000")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)
