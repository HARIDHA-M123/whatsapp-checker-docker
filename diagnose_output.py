#!/usr/bin/env python3
"""
Diagnostic script to identify why Excel output is not appearing
"""

import sys
import os
import traceback
import pandas as pd
from datetime import datetime

def check_environment():
    """Check if the environment is set up correctly"""
    print("=" * 60)
    print("DIAGNOSTIC CHECK FOR EXCEL OUTPUT")
    print("=" * 60)
    
    # Check Python version
    print(f"Python version: {sys.version}")
    
    # Check current working directory
    print(f"Current directory: {os.getcwd()}")
    
    # Check if required packages are available
    try:
        import pandas
        print("✅ pandas: Available")
    except ImportError as e:
        print(f"❌ pandas: Not available - {e}")
        return False
        
    try:
        import openpyxl
        print("✅ openpyxl: Available")
    except ImportError as e:
        print(f"❌ openpyxl: Not available - {e}")
        return False
    
    # Check if we can create a simple Excel file
    try:
        test_data = [{"test": "data", "value": 123}]
        df = pd.DataFrame(test_data)
        test_file = "diagnostic_test.xlsx"
        df.to_excel(test_file, index=False)
        print("✅ Excel file creation: Working")
        if os.path.exists(test_file):
            os.remove(test_file)
        return True
    except Exception as e:
        print(f"❌ Excel file creation: Failed - {e}")
        traceback.print_exc()
        return False

def test_direct_excel_creation():
    """Test direct Excel creation with WhatsApp format"""
    print("\n" + "-" * 60)
    print("TESTING DIRECT EXCEL CREATION")
    print("-" * 60)
    
    # Create sample data in the exact format we want
    sample_data = [{
        "phone_number": "+1234567890",
        "status": "VALID",
        "whatsapp_status": "REGISTERED", 
        "accuracy": "HIGH",
        "message": "Diagnostic test data",
        "checked_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "response_time": 1.23,
        "is_registered": True
    }]
    
    try:
        df = pd.DataFrame(sample_data)
        filename = f"diagnostic_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        df.to_excel(filename, index=False)
        print(f"✅ Successfully created: {filename}")
        print("✅ Excel output is working correctly!")
        print("\nData that was saved:")
        print(df.to_string(index=False))
        return True
    except Exception as e:
        print(f"❌ Failed to create Excel file: {e}")
        traceback.print_exc()
        return False

def check_checker_files():
    """Check if the checker files exist and have Excel output code"""
    print("\n" + "-" * 60)
    print("CHECKING CHECKER FILES")
    print("-" * 60)
    
    checker_files = [
        "test_run.py",
        "test_run_clean.py", 
        "simple_checker.py",
        "run_checker.py"
    ]
    
    for file in checker_files:
        if os.path.exists(file):
            print(f"✅ {file}: Exists")
            # Check if it contains Excel output code
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    if 'to_excel' in content:
                        print(f"   📊 Contains Excel output code")
                    else:
                        print(f"   ⚠️  May be missing Excel output code")
            except Exception as e:
                print(f"   ❌ Error reading file: {e}")
        else:
            print(f"❌ {file}: Not found")

def main():
    """Run all diagnostics"""
    print("Starting diagnostic checks...")
    
    # Check environment
    env_ok = check_environment()
    
    if env_ok:
        # Test direct Excel creation
        excel_ok = test_direct_excel_creation()
        
        # Check checker files
        check_checker_files()
        
        print("\n" + "=" * 60)
        print("DIAGNOSTIC SUMMARY")
        print("=" * 60)
        if excel_ok:
            print("✅ Environment is properly configured for Excel output")
            print("✅ Excel file creation is working")
            print("\nNEXT STEPS:")
            print("1. Run one of the checker scripts:")
            print("   python test_run_clean.py")
            print("   python test_run.py")
            print("   python simple_checker.py")
            print("2. Look for Excel files created in the current directory")
            print("3. Files will be named like: whatsapp_results_*.xlsx")
        else:
            print("❌ There's an issue with Excel file creation")
            print("Please check the error messages above")
    else:
        print("❌ Environment is not properly configured")
        print("Please install required packages:")
        print("pip install pandas openpyxl")

if __name__ == "__main__":
    main()