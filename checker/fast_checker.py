from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
from datetime import datetime
from typing import Dict, Any

def check_whatsapp_number(number, driver=None):
    """
    Fast and accurate WhatsApp number checker
    Returns:
        dict: Detailed result information
    """
    close_driver = False
    if driver is None:
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.add_argument('--headless')  # Run in background for speed
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        driver = webdriver.Chrome(options=options)
        driver.get('https://web.whatsapp.com')
        close_driver = True

    start_time = time.time()
    checked_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    try:
        print(f"[FAST CHECK] Searching for number: {number}")
        wait = WebDriverWait(driver, 5)
        
        # Enter number in URL directly for faster checking
        driver.get(f'https://web.whatsapp.com/send/?phone={number.replace("+", "")}')
        time.sleep(2)  # Short wait for page load
        
        # Quick check for invalid number message
        try:
            invalid_msg = driver.find_element(By.XPATH, "//*[contains(text(), 'Phone number shared via url is invalid')]")
            if invalid_msg.is_displayed():
                end_time = time.time()
                return {
                    "phone_number": number,
                    "status": "INVALID",
                    "whatsapp_status": "NOT REGISTERED",
                    "accuracy": "HIGH",
                    "message": "Phone number shared via url is invalid",
                    "checked_at": checked_at,
                    "response_time": round(end_time - start_time, 2),
                    "is_registered": False
                }
        except:
            pass

        # Look for the chat interface
        try:
            # If chat interface loads, number is registered
            chat_interface = wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class, '_3B19s')]")))
            end_time = time.time()
            print(f"[FAST RESULT] Number {number} is REGISTERED on WhatsApp")
            return {
                "phone_number": number,
                "status": "VALID",
                "whatsapp_status": "REGISTERED",
                "accuracy": "HIGH",
                "message": "Chat interface loaded successfully",
                "checked_at": checked_at,
                "response_time": round(end_time - start_time, 2),
                "is_registered": True
            }
        except TimeoutException:
            # If we timeout waiting for chat interface, number is not registered
            end_time = time.time()
            print(f"[FAST RESULT] Number {number} is NOT registered on WhatsApp (timeout)")
            return {
                "phone_number": number,
                "status": "VALID",
                "whatsapp_status": "NOT REGISTERED",
                "accuracy": "HIGH",
                "message": "Timeout waiting for chat interface",
                "checked_at": checked_at,
                "response_time": round(end_time - start_time, 2),
                "is_registered": False
            }
        except Exception as e:
            print(f"[FAST DEBUG] Exception in chat interface check: {e}")
            pass

        # Final check for registration status
        try:
            status = driver.find_element(By.XPATH, "//*[contains(text(), 'Phone number is not on WhatsApp')]")
            if status.is_displayed():
                end_time = time.time()
                print(f"[FAST RESULT] Number {number} is NOT registered on WhatsApp (explicit message)")
                return {
                    "phone_number": number,
                    "status": "VALID",
                    "whatsapp_status": "NOT REGISTERED",
                    "accuracy": "HIGH",
                    "message": "Explicit 'not on WhatsApp' message found",
                    "checked_at": checked_at,
                    "response_time": round(end_time - start_time, 2),
                    "is_registered": False
                }
        except:
            # If we can't find the "not on WhatsApp" message and we got this far, likely registered
            end_time = time.time()
            print(f"[FAST RESULT] Number {number} assumed to be REGISTERED (no negative indicators)")
            return {
                "phone_number": number,
                "status": "VALID",
                "whatsapp_status": "REGISTERED",
                "accuracy": "MEDIUM",
                "message": "No negative indicators found, assuming registered",
                "checked_at": checked_at,
                "response_time": round(end_time - start_time, 2),
                "is_registered": True
            }

        # Default to not registered if we're unsure
        end_time = time.time()
        print(f"[FAST RESULT] Number {number} defaulting to NOT registered")
        return {
            "phone_number": number,
            "status": "VALID",
            "whatsapp_status": "NOT REGISTERED",
            "accuracy": "LOW",
            "message": "Defaulting to not registered",
            "checked_at": checked_at,
            "response_time": round(end_time - start_time, 2),
            "is_registered": False
        }

    finally:
        if close_driver:
            driver.quit()