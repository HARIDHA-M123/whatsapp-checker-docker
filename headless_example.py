#!/usr/bin/env python3
"""
Headless WhatsApp Checker Example
This script shows how to run WhatsApp Web completely in the background.
"""

from enhanced_whatsapp_checker import WhatsAppChecker, check_single_number, check_multiple_numbers

def demo_headless_single_check():
    """Demo single number check in headless mode"""
    print("=" * 50)
    print("HEADLESS SINGLE NUMBER CHECK")
    print("=" * 50)
    
    # Check a single number in headless mode
    phone_number = "+919585914267"  # Replace with actual number
    result = check_single_number(phone_number, "headless_demo", headless=True)
    
    print(f"Number: {result['phone_number']}")
    print(f"Status: {result['whatsapp_status']}")
    print(f"Message: {result['message']}")

def demo_headless_multiple_check():
    """Demo multiple numbers check in headless mode"""
    print("\n" + "=" * 50)
    print("HEADLESS MULTIPLE NUMBERS CHECK")
    print("=" * 50)
    
    # Check multiple numbers in headless mode
    phone_numbers = [
        "+919585914267",  # Replace with actual numbers
        "+1234567890",
        "+14155552671"
    ]
    
    results = check_multiple_numbers(phone_numbers, "headless_multi_demo", headless=True)
    
    print("\nRESULTS:")
    print("-" * 30)
    for result in results:
        status = "✅ REGISTERED" if result['is_registered'] else "❌ NOT REGISTERED"
        print(f"{result['phone_number']}: {status}")

def demo_class_based_headless():
    """Demo class-based approach with headless mode"""
    print("\n" + "=" * 50)
    print("CLASS-BASED HEADLESS CHECK")
    print("=" * 50)
    
    # Create checker instance
    checker = WhatsAppChecker("class_headless_demo")
    
    # Start session in headless mode
    if checker.start_session(headless=True):
        print("✅ Headless session started successfully")
        
        # Check a number
        result = checker.check_number("+919585914267")
        print(f"Check result: {result['whatsapp_status']}")
        
        # Close session
        checker.close_session()
        print("✅ Session closed")
    else:
        print("❌ Failed to start headless session")

if __name__ == "__main__":
    print("WhatsApp Headless Mode Demo")
    print("This runs WhatsApp Web completely in background!")
    
    # Run demos
    demo_headless_single_check()
    demo_headless_multiple_check()
    demo_class_based_headless()
    
    print("\n" + "=" * 50)
    print("HEADLESS MODE INSTRUCTIONS")
    print("=" * 50)
    print("1. First run 'python setup_login.py' to save your WhatsApp login")
    print("2. Then you can use headless mode without visible browser windows")
    print("3. Headless mode is perfect for:")
    print("   - Automated scripts")
    print("   - Server environments")
    print("   - Background processing")
    print("   - Resource-efficient operation")