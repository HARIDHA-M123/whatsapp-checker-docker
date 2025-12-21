#!/usr/bin/env python3
"""
Direct test of Excel output functionality
This script directly creates an Excel file with the exact format you want
"""

import pandas as pd
from datetime import datetime

def create_excel_output():
    """Directly create an Excel file with the format you want"""
    print("Creating direct Excel output...")
    
    # This is the EXACT format you requested
    data = [{
        "phone_number": "+1234567890",
        "status": "VALID", 
        "whatsapp_status": "REGISTERED",
        "accuracy": "HIGH",
        "message": "Number found in WhatsApp results",
        "checked_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "response_time": 2.45,
        "is_registered": True
    }]
    
    # Create DataFrame - this is what all the checker scripts now do
    df = pd.DataFrame(data)
    
    # Save to Excel - this is what all the checker scripts now do
    filename = f"direct_test_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df.to_excel(filename, index=False)
    
    print(f"✅ Created Excel file: {filename}")
    print("✅ File contains all requested columns:")
    for col in df.columns:
        print(f"   • {col}")
    
    # Show the data that would be in the file
    print("\n📊 Data that was saved:")
    print(df.to_string(index=False))
    
    return filename

if __name__ == "__main__":
    filename = create_excel_output()
    print(f"\n📁 Look for this file in your directory: {filename}")