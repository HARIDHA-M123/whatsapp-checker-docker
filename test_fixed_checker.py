#!/usr/bin/env python3
"""
Test script for the fixed WhatsApp checker
"""
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fixed_whatsapp_checker import check_whatsapp_registration_fixed

def main():
    print("Testing Fixed WhatsApp Checker")
    print("=" * 40)
    
    # Test with a sample number
    test_number = "+14155223456"  # This is a known test number
    
    print(f"Testing number: {test_number}")
    result = check_whatsapp_registration_fixed(test_number)
    
    print("\n" + "=" * 40)
    print(f"FINAL RESULT: {'REGISTERED' if result else 'NOT REGISTERED'}")
    print("=" * 40)

if __name__ == "__main__":
    main()