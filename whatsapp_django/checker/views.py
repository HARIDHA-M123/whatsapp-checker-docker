from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
import threading
import time
from datetime import datetime
import csv
import io
import os
import pandas as pd
from django.http import HttpResponse, Http404

# Global variables for batch processing
checking_status = {
    'running': False,
    'progress': 0,
    'total': 0,
    'results': []
}

def check_whatsapp_registration_compose_url(number):
    '''
    Check if a phone number is registered on WhatsApp using compose URL method
    This method works for ANY number, not just non-contacts
    '''
    print(f' Checking WhatsApp registration for: {number}')
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service
        import re
        import os
        
        # Clean and format the number
        clean_number = re.sub(r'[^\d+]', '', number)
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]  # Remove + for URL
        
        print(f' Cleaned number: {clean_number}')
        
        # Chrome profile path - use relative path instead of hardcoded
        profile_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'chrome_profile')
        
        # Ensure the profile directory exists
        os.makedirs(profile_path, exist_ok=True)
        
        # Chrome options - Make sure browser is visible
        chrome_options = Options()
        # REMOVE headless mode to show browser window - this is the key change
        # chrome_options.add_argument("--headless")  # COMMENTED OUT to show browser window
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--silent")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--disable-popup-blocking')
        chrome_options.add_argument('--disable-infobars')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--no-default-browser-check')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-images')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument("--start-maximized")  # Start maximized to ensure visibility
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        print("Setting up Chrome driver with webdriver-manager...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()  # Re-enabled to show browser window maximized
        
        # Go to WhatsApp Web compose URL
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f' Opening compose URL: {compose_url}')
        
        driver.get(compose_url)
        
        # Wait for page to load - increased time for better detection
        print("Waiting for WhatsApp Web to load...")
        time.sleep(15)
        
        # Check current URL and page content - MORE RELIABLE METHOD
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        print(f"Current URL: {current_url}")
        
        # Method 1: Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp"
        ]
        
        for error in error_indicators:
            if error in page_source:
                print(f' Number NOT registered on WhatsApp (found error: {error})')
                driver.quit()
                return False
        
        # Method 2: Look for chat interface elements with better selectors
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true'][data-tab]",
            "[data-testid='conversation-panel-body']",
            "._3Usvm",  # Message input field class
            "[data-testid='chat']",
            "[data-testid='conversation-compose-box-input']"
        ]
        
        found_chat = False
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements and any(el.is_displayed() for el in elements):
                    print(f' Number IS registered on WhatsApp (found chat interface: {selector})')
                    found_chat = True
                    break
            except:
                continue
        
        if found_chat:
            driver.quit()
            return True
        
        # Method 3: URL analysis with better logic
        if "send?phone=" in current_url and clean_number in current_url:
            # If still on send URL, check if it should have redirected to chat
            print("Waiting a bit more to see if it redirects...")
            time.sleep(5)  # Wait a bit more
            if driver.current_url == current_url:
                # Check for any chat-like elements one more time
                try:
                    # Look for any elements that indicate a chat interface
                    chat_elements = driver.find_elements(By.XPATH, "//*[contains(@class, 'copyable-text') or contains(@data-testid, 'msg')]")
                    if chat_elements:
                        print(f' Number IS registered on WhatsApp (found message elements)')
                        driver.quit()
                        return True
                except:
                    pass
                
                print(f' Number NOT registered on WhatsApp (no redirect and no chat elements)')
                driver.quit()
                return False
            else:
                print(f' Number IS registered on WhatsApp (redirected to chat)')
                driver.quit()
                return True
        
        # Final check - look for any indication of a successful load
        try:
            # Check if we have any chat-related content
            page_text = driver.find_element(By.TAG_NAME, "body").text.lower()
            chat_keywords = ["message", "chat", "whatsapp", "send", "type"]
            chat_matches = sum(1 for keyword in chat_keywords if keyword in page_text)
            
            if chat_matches >= 3:
                print(f' Number IS registered on WhatsApp (chat interface detected by content)')
                driver.quit()
                return True
        except:
            pass
        
        print(f' Number NOT registered on WhatsApp (no clear indicators)')
        driver.quit()
        return False
        
    except Exception as e:
        print(f' WebDriver error: {str(e)}')
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

def index(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'index.html')

def health_check(request):
    """Health check endpoint for deployment verification"""
    return JsonResponse({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'environment': 'production' if os.environ.get('RENDER') else 'development'
    })

@csrf_exempt
@require_http_methods(['POST'])
def initialize_session(request):
    return JsonResponse({'success': True, 'message': 'Django session ready'})

@csrf_exempt
@require_http_methods(['POST'])
def check_single(request):
    try:
        data = json.loads(request.body)
        number = data.get('number', '').strip()
        
        if not number:
            return JsonResponse({'error': 'No number provided'}, status=400)
        
        print(f'[DJANGO DEBUG] Checking {number}...')
        result = check_whatsapp_registration_compose_url(number)
        
        return JsonResponse({
            'number': number,
            'registered': result,
            'message': 'REGISTERED on WhatsApp' if result else 'NOT REGISTERED on WhatsApp',
            'timestamp': datetime.now().strftime('%H:%M:%S')
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(['POST'])
def check_single_with_session(request):
    try:
        data = json.loads(request.body)
        number = data.get('number', '').strip()
        
        if not number:
            return JsonResponse({'error': 'No number provided'}, status=400)
        
        print(f'[DJANGO DEBUG] Checking {number} with existing session...')
        result = check_whatsapp_with_existing_session(number)
        
        return JsonResponse({
            'number': number,
            'registered': result,
            'message': 'REGISTERED on WhatsApp' if result else 'NOT REGISTERED on WhatsApp',
            'timestamp': datetime.now().strftime('%H:%M:%S')
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def check_whatsapp_with_existing_session(number):
    '''
    Check if a phone number is registered on WhatsApp using existing session
    '''
    print(f'=== CHECKING WHATSAPP REGISTRATION FOR: {number} ===')
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service
        import re
        import os
        
        # Clean and format the number
        clean_number = re.sub(r'[^\d+]', '', number)
        if clean_number.startswith('+'):
            clean_number = clean_number[1:]  # Remove + for URL
        
        print(f' Cleaned number: {clean_number}')
        
        # Chrome profile path - use existing profile
        profile_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'chrome_profile')
        
        print(f' Using Chrome profile path: {profile_path}')
        
        # Ensure the profile directory exists
        os.makedirs(profile_path, exist_ok=True)
        
        # Chrome options - Make sure browser is visible and use existing session
        chrome_options = Options()
        # REMOVE headless mode to show browser window
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--silent")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument(f'--user-data-dir={profile_path}')
        chrome_options.add_argument('--profile-directory=Default')
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--disable-popup-blocking')
        chrome_options.add_argument('--disable-infobars')
        chrome_options.add_argument('--no-first-run')
        chrome_options.add_argument('--no-default-browser-check')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-images')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-automation")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        
        # Handle Chrome automation detection
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        
        print("Setting up Chrome driver with webdriver-manager...")
        service = Service(ChromeDriverManager().install())
        
        print("Starting Chrome browser with existing session...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        # Execute script to remove webdriver property
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("Browser started. YOU SHOULD SEE A CHROME WINDOW ON YOUR SCREEN!")
        
        # First, go to WhatsApp Web to ensure session is loaded
        print("Loading WhatsApp Web to use existing session...")
        driver.get('https://web.whatsapp.com')
        
        # Wait for session to load
        print("Waiting for session to load (15 seconds)...")
        time.sleep(15)
        
        # Check if we're logged in
        current_url = driver.current_url
        print(f"Current URL after loading WhatsApp Web: {current_url}")
        
        # Go to WhatsApp Web compose URL
        compose_url = f'https://web.whatsapp.com/send?phone={clean_number}'
        print(f' Opening compose URL: {compose_url}')
        
        driver.get(compose_url)
        
        # Wait for page to load - increased time for better detection
        print("Waiting for WhatsApp Web to load (20 seconds)...")
        time.sleep(20)
        
        # Check current URL and page content - MORE RELIABLE METHOD
        current_url = driver.current_url
        page_source = driver.page_source.lower()
        
        print(f"Current URL after loading compose URL: {current_url}")
        print(f"Page title: {driver.title}")
        
        # Method 1: Check for error messages
        error_indicators = [
            "invalid phone",
            "not on whatsapp",
            "phone number shared via url is invalid",
            "this contact does not have whatsapp",
            "unable to find contact"
        ]
        
        print("Checking for error messages...")
        for error in error_indicators:
            if error in page_source:
                print(f' Number NOT registered on WhatsApp (found error: {error})')
                driver.quit()
                return False
        
        # Method 2: Look for chat interface elements with better selectors
        chat_indicators = [
            "[data-testid='compose-box-input']",
            "[contenteditable='true'][data-tab]",
            "[data-testid='conversation-panel-body']",
            "._3Usvm",  # Message input field class
            "[data-testid='chat']",
            "[data-testid='conversation-compose-box-input']",
            "[data-testid='send']"
        ]
        
        print("Checking for chat interface elements...")
        found_chat = False
        for selector in chat_indicators:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements and any(el.is_displayed() for el in elements):
                    print(f' Number IS registered on WhatsApp (found chat interface: {selector})')
                    found_chat = True
                    break
                else:
                    print(f' No elements found for selector: {selector}')
            except Exception as e:
                print(f' Error checking selector {selector}: {e}')
                continue
        
        if found_chat:
            driver.quit()
            return True
        
        # Method 3: URL analysis with better logic
        if "send?phone=" in current_url and clean_number in current_url:
            # If still on send URL, check if it should have redirected to chat
            print("Still on send URL. Waiting a bit more to see if it redirects...")
            time.sleep(10)  # Wait a bit more
            if driver.current_url == current_url:
                # Check for any chat-like elements one more time
                try:
                    # Look for any elements that indicate a chat interface
                    chat_elements = driver.find_elements(By.XPATH, "//*[contains(@class, 'copyable-text') or contains(@data-testid, 'msg') or contains(@data-testid, 'send')]")
                    if chat_elements:
                        print(f' Number IS registered on WhatsApp (found message elements)')
                        driver.quit()
                        return True
                    else:
                        print(' No chat elements found with XPath check')
                except Exception as e:
                    print(f' Error with XPath check: {e}')
                
                print(f' Number NOT registered on WhatsApp (no redirect and no chat elements)')
                driver.quit()
                return False
            else:
                print(f' Number IS registered on WhatsApp (redirected to chat)')
                print(f' New URL: {driver.current_url}')
                driver.quit()
                return True
        
        # Final check - look for any indication of a successful load
        try:
            # Check if we have any chat-related content
            page_text = driver.find_element(By.TAG_NAME, "body").text.lower()
            chat_keywords = ["message", "chat", "whatsapp", "send", "type", "messaging"]
            chat_matches = sum(1 for keyword in chat_keywords if keyword in page_text)
            
            print(f' Found {chat_matches} chat-related keywords in page text')
            
            if chat_matches >= 2:  # Reduced threshold
                print(f' Number IS registered on WhatsApp (chat interface detected by content)')
                driver.quit()
                return True
        except Exception as e:
            print(f' Error in final content check: {e}')
        
        print(f' Number NOT registered on WhatsApp (no clear indicators)')
        driver.quit()
        return False
        
    except Exception as e:
        print(f' WebDriver error: {str(e)}')
        import traceback
        traceback.print_exc()
        try:
            driver.quit()
        except:
            pass
        return False

@csrf_exempt
@require_http_methods(['POST'])
def check_batch(request):
    global checking_status
    
    try:
        data = json.loads(request.body)
        numbers = data.get('numbers', [])
        
        if not numbers:
            return JsonResponse({'error': 'No numbers provided'}, status=400)
        
        checking_status = {'running': True, 'progress': 0, 'total': len(numbers), 'results': []}
        
        def batch_process():
            global checking_status
            print(f'[BATCH] Starting batch of {len(numbers)} numbers')
            for i, number in enumerate(numbers):
                try:
                    result = check_whatsapp_registration_compose_url(number.strip())
                    checking_status['results'].append({
                        'number': number,
                        'registered': result,
                        'message': 'REGISTERED on WhatsApp' if result else 'NOT REGISTERED on WhatsApp'
                    })
                    checking_status['progress'] = i + 1
                    time.sleep(3)
                except Exception as e:
                    checking_status['results'].append({
                        'number': number,
                        'error': str(e)
                    })
            
            # Generate result files when batch is complete
            if checking_status['results']:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                csv_filename = f'whatsapp_results_{timestamp}.csv'
                excel_filename = f'whatsapp_results_{timestamp}.xlsx'
                
                # Create results directory if it doesn't exist
                results_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'results')
                os.makedirs(results_dir, exist_ok=True)
                
                # Generate CSV file
                csv_path = os.path.join(results_dir, csv_filename)
                with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(['Phone Number', 'Status', 'Registered'])
                    for result in checking_status['results']:
                        if 'error' in result:
                            writer.writerow([result['number'], f"Error: {result['error']}", 'ERROR'])
                        else:
                            status = 'REGISTERED' if result['registered'] else 'NOT REGISTERED'
                            writer.writerow([result['number'], status, result['registered']])
                
                # Generate Excel file
                excel_path = os.path.join(results_dir, excel_filename)
                df_data = []
                for result in checking_status['results']:
                    if 'error' in result:
                        df_data.append({
                            'Phone Number': result['number'],
                            'Status': f"Error: {result['error']}",
                            'Registered': 'ERROR'
                        })
                    else:
                        status = 'REGISTERED' if result['registered'] else 'NOT REGISTERED'
                        df_data.append({
                            'Phone Number': result['number'],
                            'Status': status,
                            'Registered': result['registered']
                        })
                
                df = pd.DataFrame(df_data)
                df.to_excel(excel_path, index=False, engine='openpyxl')
                
                # Add file information to status
                checking_status['result_file'] = {
                    'csv_file': csv_filename,
                    'excel_file': excel_filename
                }
            
            checking_status['running'] = False
        
        thread = threading.Thread(target=batch_process)
        thread.daemon = True
        thread.start()
        
        return JsonResponse({'message': 'Batch checking started', 'total': len(numbers)})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_status(request):
    global checking_status
    return JsonResponse(checking_status)

def session_status(request):
    return JsonResponse({
        'initialized': True,
        'driver_active': True
    })

@csrf_exempt
@require_http_methods(['POST'])
def upload_file(request):
    try:
        if 'file' not in request.FILES:
            return JsonResponse({'error': 'No file uploaded'}, status=400)
        
        uploaded_file = request.FILES['file']
        
        if uploaded_file.size > 5 * 1024 * 1024:  # 5MB limit
            return JsonResponse({'error': 'File too large (max 5MB)'}, status=400)
        
        numbers = []
        file_name = uploaded_file.name.lower()
        
        try:
            if file_name.endswith('.txt'):
                # Process text file
                content = uploaded_file.read().decode('utf-8')
                numbers = [line.strip() for line in content.split('\n') if line.strip()]
                
            elif file_name.endswith('.csv'):
                # Process CSV file
                content = uploaded_file.read().decode('utf-8')
                csv_reader = csv.reader(io.StringIO(content))
                
                for row in csv_reader:
                    if row and row[0].strip():
                        numbers.append(row[0].strip())
                        
            else:
                return JsonResponse({'error': 'Unsupported file format. Use .txt or .csv'}, status=400)
            
            # Clean and validate numbers
            clean_numbers = []
            for num in numbers:
                clean_num = str(num).strip()
                if clean_num and len(clean_num) >= 10:
                    clean_numbers.append(clean_num)
            
            if not clean_numbers:
                return JsonResponse({'error': 'No valid phone numbers found in file'}, status=400)
            
            return JsonResponse({
                'success': True,
                'numbers': clean_numbers,
                'count': len(clean_numbers),
                'message': f'Successfully loaded {len(clean_numbers)} phone numbers'
            })
            
        except Exception as e:
            return JsonResponse({'error': f'Error processing file: {str(e)}'}, status=500)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def test_page(request):
    return render(request, 'test.html')

def session_test_page(request):
    return render(request, 'session_test.html')

def test_api(request):
    return JsonResponse({
        'status': 'Django API is working!',
        'method': request.method,
        'timestamp': datetime.now().strftime('%H:%M:%S')
    })

def download_results(request, filename):
    """Download results file"""
    try:
        import os
        from django.http import HttpResponse, Http404
        
        # Define the results directory
        results_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'results')
        file_path = os.path.join(results_dir, filename)
        
        # Check if file exists
        if not os.path.exists(file_path):
            raise Http404("File not found")
        
        # Determine content type based on file extension
        if filename.endswith('.csv'):
            content_type = 'text/csv'
        elif filename.endswith('.xlsx'):
            content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        else:
            content_type = 'application/octet-stream'
        
        # Read and return the file
        with open(file_path, 'rb') as f:
            response = HttpResponse(f.read(), content_type=content_type)
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def realtime_feedback_page(request):
    return render(request, 'realtime_feedback.html')
