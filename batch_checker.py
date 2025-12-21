#!/usr/bin/env python3
"""
Batch WhatsApp Number Checker
Reads numbers from .txt files and checks if they're registered on WhatsApp
"""

import sys
import os
import time
from datetime import datetime
from whatsapp.selenium_checker import check_whatsapp_number
from whatsapp.utils import read_numbers_from_file, get_all_number_files, save_results, save_results_to_excel, validate_phone_number
import pandas as pd

def batch_check_from_file(file_path: str):
    """Check all numbers from a single file"""
    print(f"\n{'='*60}")
    print(f"WhatsApp Batch Number Verification")
    print(f"{'='*60}")
    print(f"File: {file_path}")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    numbers = read_numbers_from_file(file_path)
    if not numbers:
        print("No valid numbers found in file.")
        return []
    
    results = []
    driver = None
    
    try:
        # Initialize browser once for all checks using persistent profile
        from whatsapp.selenium_checker import create_persistent_driver, initialize_whatsapp_session
        
        print("🚀 Initializing persistent WhatsApp session...")
        driver = create_persistent_driver()
        
        if not initialize_whatsapp_session(driver):
            print("❌ Failed to initialize WhatsApp session")
            return []
        
        print("✅ WhatsApp session ready! Starting batch check...")
        
        for i, number in enumerate(numbers, 1):
            validated_number = validate_phone_number(number)
            if not validated_number:
                print(f"[{i}/{len(numbers)}] Skipping invalid number: {number}")
                continue
                
            print(f"\n[{i}/{len(numbers)}] Checking: {validated_number}")
            
            try:
                result = check_whatsapp_number(validated_number, driver)
                results.append(result)
                
                status = "✓ REGISTERED" if result['is_registered'] else "✗ NOT REGISTERED"
                print(f"Result: {validated_number} is {status} (Response time: {result['response_time']}s)")
                
                # Small delay between checks
                time.sleep(2)
                
            except Exception as e:
                print(f"❌ Error checking {validated_number}: {e}")
                # Add error result
                error_result = {
                    "phone_number": validated_number,
                    "status": "ERROR",
                    "whatsapp_status": "UNKNOWN",
                    "accuracy": "LOW",
                    "message": str(e),
                    "checked_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    "response_time": 0,
                    "is_registered": False
                }
                results.append(error_result)
    
    except KeyboardInterrupt:
        print("\n🛑 Stopped by user.")
    except Exception as e:
        print(f"❌ Error during batch checking: {e}")
    finally:
        if driver:
            print("Closing browser...")
            driver.quit()
    
    return results

def batch_check_all_files():
    """Check numbers from all .txt files in C:/num/"""
    print(f"\n{'='*60}")
    print("WhatsApp Batch Number Checker")
    print(f"{'='*60}")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    txt_files = get_all_number_files()
    if not txt_files:
        print("No .txt files found in C:/num/")
        return
    
    print(f"Found {len(txt_files)} file(s) to process:")
    for file in txt_files:
        print(f"  - {os.path.basename(file)}")
    
    choice = input("\nProcess all files? (y/n): ").lower().strip()
    if choice != 'y':
        print("Cancelled.")
        return
    
    all_results = []
    
    for file_path in txt_files:
        print(f"\n{'#'*60}")
        print(f"Processing File: {os.path.basename(file_path)}")
        print(f"{'#'*60}")
        
        file_results = batch_check_from_file(file_path)
        all_results.extend(file_results)
        
        # Save intermediate results to Excel
        if file_results:
            filename = os.path.splitext(os.path.basename(file_path))[0]
            intermediate_file = f"C:/num/results_{filename}.xlsx"
            save_results_to_excel(file_results, intermediate_file)
    
    # Save final combined results
    if all_results:
        # Save to Excel
        save_results_to_excel(all_results, "C:/num/final_results.xlsx")
        
        # Also save to text format for compatibility
        # Convert to old format for save_results function
        old_format_results = {result['phone_number']: result['is_registered'] for result in all_results}
        save_results(old_format_results, "C:/num/final_results.txt")
        
        print(f"\n{'='*60}")
        print("FINAL SUMMARY")
        print(f"{'='*60}")
        registered_count = sum(1 for result in all_results if result['is_registered'])
        total_count = len(all_results)
        print(f"Total numbers checked: {total_count}")
        print(f"Registered: {registered_count}")
        print(f"Not registered: {total_count - registered_count}")
        print(f"Success rate: {(registered_count/total_count)*100:.2f}%")
        print(f"Results saved to: C:/num/final_results.xlsx")
        print(f"Text results saved to: C:/num/final_results.txt")
        print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")

def main():
    """Main function"""
    if len(sys.argv) > 1:
        # Check specific file
        file_path = sys.argv[1]
        if not os.path.exists(file_path):
            print(f"Error: File not found: {file_path}")
            return
        
        results = batch_check_from_file(file_path)
        if results:
            # Save results with file-specific name
            filename = os.path.splitext(os.path.basename(file_path))[0]
            output_file = f"C:/num/results_{filename}.xlsx"
            save_results_to_excel(results, output_file)
    else:
        # Check all files in directory
        batch_check_all_files()

if __name__ == "__main__":
    main()