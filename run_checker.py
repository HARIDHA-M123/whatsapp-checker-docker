from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from checker.whatsapp_checker import check_whatsapp_number
import time
from datetime import datetime
import pandas as pd
import os

def main():
    # Setup Chrome options
    options = Options()
    options.add_argument("--start-maximized")  # Start maximized
    options.add_argument("--disable-notifications")  # Disable notifications
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    
    print("=" * 60)
    print("WhatsApp Number Verification Tool")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # List to store all results for Excel export
    all_results = []
    
    # Initialize the Chrome WebDriver
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        print("✅ Browser started successfully")
        
        # Go to WhatsApp Web
        driver.get("https://web.whatsapp.com")
        print("\n📱 Please scan the QR code in the browser window")
        input("\nAfter scanning the QR code and WhatsApp Web loads, press Enter to continue...")
        
        while True:
            # Get number from user
            number = input("\nEnter the phone number to check (or 'exit' to quit): ")
            if number.lower() == 'exit':
                break
                
            # Clean the number
            number = number.strip()
            if not number.startswith('+'):
                number = '+' + number
                
            print(f"\n🔍 Checking number: {number}")
            try:
                result = check_whatsapp_number(number, driver)
                all_results.append(result)
                
                # Display results in the new format
                print(f"\nPhone Number     : {result['phone_number']}")
                print(f"Status           : {result['status']}")
                print(f"WhatsApp Status   : {result['whatsapp_status']}")
                print(f"Accuracy         : {result['accuracy']}")
                print(f"Message          : {result['message']}")
                print(f"Checked At       : {result['checked_at']}")
                print(f"Response Time    : {result['response_time']} seconds")
                
            except Exception as e:
                print(f"\n⚠️ Error checking number: {e}")
                
            print("\n" + "-"*50)
            
    except Exception as e:
        print(f"\n❌ Error starting browser: {e}")
    
    finally:
        # Save all results to Excel
        if all_results:
            df = pd.DataFrame(all_results)
            excel_file = f"whatsapp_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            df.to_excel(excel_file, index=False)
            print(f"\n📊 All results saved to Excel file: {excel_file}")
            
        input("\nPress Enter to close the browser...")
        try:
            driver.quit()
        except:
            pass
        print(f"\n👋 Session ended at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("Goodbye!")

if __name__ == "__main__":
    main()