from checker.whatsapp_checker import check_whatsapp_number
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime
import pandas as pd
import os

def create_driver():
    """Create a Chrome driver with persistent profile"""
    options = Options()
    options.add_argument(r'--user-data-dir=.\chrome_profile')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--remote-debugging-port=9222')
    
    # Use webdriver-manager to automatically download and manage ChromeDriver
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

def test_single_number():
    """Test a single number"""
    number = "+919943899583"  # Replace with a real number you want to check
    
    print("=" * 60)
    print("WhatsApp Number Verification Tool")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Target Number: {number}")
    print("-" * 60)
    
    driver = None
    try:
        # Create driver
        print("📱 Opening Chrome browser...")
        driver = create_driver()
        print("🌐 Navigating to WhatsApp Web...")
        driver.get('https://web.whatsapp.com')
        
        print("📷 Please scan the QR code in the browser window that opened")
        input("After scanning QR code and WhatsApp Web loads, press Enter to continue...")
        
        # Check the number
        print(f"📞 Checking number: {number}")
        result = check_whatsapp_number(number, driver)
        
        # Display results in the new format
        print("\n" + "=" * 60)
        print("VERIFICATION RESULTS")
        print("=" * 60)
        print(f"Phone Number     : {result['phone_number']}")
        print(f"Status           : {result['status']}")
        print(f"WhatsApp Status   : {result['whatsapp_status']}")
        print(f"Accuracy         : {result['accuracy']}")
        print(f"Message          : {result['message']}")
        print(f"Checked At       : {result['checked_at']}")
        print(f"Response Time    : {result['response_time']} seconds")
        print("=" * 60)
        
        # Save to Excel
        results_data = [result]
        df = pd.DataFrame(results_data)
        excel_file = "whatsapp_results.xlsx"
        df.to_excel(excel_file, index=False)
        print(f"\n✅ Results saved to Excel file: {excel_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        
    finally:
        if driver:
            input("\nPress Enter to close browser...")
            driver.quit()
        
    print("\nTest completed!")

if __name__ == "__main__":
    test_single_number()