#!/usr/bin/env python3
"""
Simple Headless WhatsApp Checker
Replace the test number with your actual number to check
"""

from ultra_silent_checker import ultra_silent_whatsapp_check

def main():
    print("=" * 50)
    print("SIMPLE HEADLESS WHATSAPP CHECKER")
    print("=" * 50)
    
    # Replace this with the actual number you want to check
    phone_number = "+919585914267"  # Your number
    
    print(f"Checking if {phone_number} is registered on WhatsApp...")
    print("Running completely in background - no browser windows will appear")
    print()
    
    result = ultra_silent_whatsapp_check(phone_number)
    
    print("\n" + "=" * 50)
    print("FINAL RESULT")
    print("=" * 50)
    
    if result is True:
        print(f"✅ {phone_number} is REGISTERED on WhatsApp")
    elif result is False:
        print(f"❌ {phone_number} is NOT registered on WhatsApp")
    else:
        print(f"⚠️  Could not determine status for {phone_number}")
        print("💡 Make sure you've run 'python setup_login.py' first to save your login")

if __name__ == "__main__":
    main()