#!/usr/bin/env python3
"""
Simple browser test to check if Chrome opens
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_browser_opening():
    print("Testing if Chrome browser opens...")
    
    try:
        # Simple Chrome options
        chrome_options = Options()
        # Make sure headless mode is DISABLED
        # chrome_options.add_argument("--headless")  # This line is commented out
        
        print("Setting up Chrome driver...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        print("Opening Google...")
        driver.get("https://www.google.com")
        
        print("Browser opened successfully! Title:", driver.title)
        print("Browser should be visible on your screen.")
        
        # Wait 10 seconds so you can see it
        print("Waiting 10 seconds...")
        time.sleep(10)
        
        driver.quit()
        print("Browser closed.")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_browser_opening()