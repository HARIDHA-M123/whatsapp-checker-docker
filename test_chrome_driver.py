#!/usr/bin/env python3
"""
Simple test to check if ChromeDriver is working
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def test_chrome_driver():
    print("Testing ChromeDriver installation...")
    
    try:
        # Setup Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1280,720")
        
        # Remove headless to see the browser
        # chrome_options.add_argument("--headless")
        
        print("Installing/finding ChromeDriver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        print("Loading Google...")
        driver.get("https://www.google.com")
        
        time.sleep(3)
        
        title = driver.title
        print(f"Page title: {title}")
        
        if "Google" in title:
            print("SUCCESS: ChromeDriver is working correctly!")
        else:
            print("WARNING: Page title doesn't match expected value")
            
        print("Closing browser...")
        driver.quit()
        return True
        
    except Exception as e:
        print(f"ERROR: ChromeDriver test failed: {e}")
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

if __name__ == "__main__":
    result = test_chrome_driver()
    print(f"Test completed with result: {result}")