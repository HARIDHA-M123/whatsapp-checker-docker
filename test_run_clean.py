from whatsapp.selenium_checker import check_whatsapp_number, create_persistent_driver, initialize_whatsapp_session
import pandas as pd
from datetime import datetime
import traceback

def test_single_number():
    """Test a single number with persistent session"""
    number = "+919943899583"  # Replace with a real number you want to check
    
    print("=" * 60)
    print("WhatsApp Number Verification Tool")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Target Number: {number}")
    print("-" * 60)
    
    # Create persistent driver
    print("📱 Creating persistent Chrome driver...")
    driver = create_persistent_driver()
    
    try:
        print("🌐 Initializing WhatsApp session...")
        # Initialize session (will use saved login if available)
        if not initialize_whatsapp_session(driver):
            print("❌ Failed to initialize WhatsApp session")
            return
        
        # Check the number
        print(f"📞 Checking number: {number}")
        result = check_whatsapp_number(number, driver)
        
        print("✅ Number check completed!")
        print(f"📊 Result type: {type(result)}")
        
        # Display results in the new format
        print("\n" + "=" * 60)
        print("VERIFICATION RESULTS")
        print("=" * 60)
        
        # Check if result is a dictionary (new format) or boolean (old format)
        if isinstance(result, dict):
            print("🆕 NEW FORMAT DETECTED")
            print(f"Phone Number     : {result['phone_number']}")
            print(f"Status           : {result['status']}")
            print(f"WhatsApp Status  : {result['whatsapp_status']}")
            print(f"Accuracy         : {result['accuracy']}")
            print(f"Message          : {result['message']}")
            print(f"Checked At       : {result['checked_at']}")
            print(f"Response Time    : {result['response_time']} seconds")
            
            # Save to Excel
            print("\n💾 Saving to Excel...")
            try:
                results_data = [result]
                df = pd.DataFrame(results_data)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                excel_file = f"whatsapp_check_{timestamp}.xlsx"
                df.to_excel(excel_file, index=False)
                print(f"✅ Results saved to Excel file: {excel_file}")
            except Exception as e:
                print(f"❌ Error saving to Excel: {e}")
                traceback.print_exc()
        else:
            print("🔄 OLD FORMAT DETECTED - Converting...")
            # Convert old boolean format to new dictionary format
            converted_result = {
                "phone_number": number,
                "status": "UNKNOWN",
                "whatsapp_status": "REGISTERED" if result else "NOT REGISTERED",
                "accuracy": "UNKNOWN",
                "message": "Converted from old format",
                "checked_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "response_time": 0,
                "is_registered": bool(result)
            }
            
            print(f"Phone Number     : {converted_result['phone_number']}")
            print(f"Status           : {converted_result['status']}")
            print(f"WhatsApp Status  : {converted_result['whatsapp_status']}")
            print(f"Accuracy         : {converted_result['accuracy']}")
            print(f"Message          : {converted_result['message']}")
            print(f"Checked At       : {converted_result['checked_at']}")
            print(f"Response Time    : {converted_result['response_time']} seconds")
            
            # Save to Excel
            print("\n💾 Saving to Excel...")
            try:
                results_data = [converted_result]
                df = pd.DataFrame(results_data)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                excel_file = f"whatsapp_check_{timestamp}.xlsx"
                df.to_excel(excel_file, index=False)
                print(f"✅ Results saved to Excel file: {excel_file}")
            except Exception as e:
                print(f"❌ Error saving to Excel: {e}")
                traceback.print_exc()
        
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error during execution: {e}")
        traceback.print_exc()
    finally:
        print("\n🚪 Closing browser...")
        input("Press Enter to close browser...")
        driver.quit()
        print("👋 Browser closed!")


if __name__ == "__main__":
    print("🚀 Starting test_run_clean.py with debug output...")
    test_single_number()
    print("🏁 Script completed!")