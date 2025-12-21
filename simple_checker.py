from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from checker.whatsapp_checker import check_whatsapp_number
import pandas as pd
from datetime import datetime

def main():
    # Setup Chrome options
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    
    print("=" * 60)
    print("Simple WhatsApp Number Checker")
    print("=" * 60)
    
    # List to store all results for Excel export
    all_results = []
    
    # Initialize the Chrome WebDriver
    try:
        driver = webdriver.Chrome(options=options)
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
                print(f"WhatsApp Status  : {result['whatsapp_status']}")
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
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            excel_file = f"whatsapp_results_{timestamp}.xlsx"
            df.to_excel(excel_file, index=False)
            print(f"\n📊 All results saved to Excel file: {excel_file}")
            
        input("\nPress Enter to close the browser...")
        try:
            driver.quit()
        except:
            pass
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    main()