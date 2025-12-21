# Running WhatsApp Web in Background Mode

This document explains how to run WhatsApp Web completely in the background without opening visible browser tabs.

## How It Works

The solution uses Selenium's "headless" mode which runs the browser completely in the background without any visible UI.

## Key Features

- ✅ No visible browser windows
- ✅ Runs completely in background
- ✅ Saves system resources
- ✅ Perfect for automated scripts
- ✅ No UI interference

## Implementation Methods

### 1. Using WhatsAppSessionManager (Recommended)

```python
from whatsapp_session_manager import WhatsAppSessionManager

# Create session manager
session_manager = WhatsAppSessionManager("my_session")

# Create headless driver
driver = session_manager.create_driver(headless=True)

# Use driver as normal
driver.get("https://web.whatsapp.com")
```

### 2. Using Enhanced WhatsApp Checker

```python
from enhanced_whatsapp_checker import WhatsAppChecker

# Create checker
checker = WhatsAppChecker("my_session")

# Start in headless mode
checker.start_session(headless=True)

# Check numbers
result = checker.check_number("+1234567890")

# Close session
checker.close_session()
```

### 3. Using Convenience Functions

```python
from enhanced_whatsapp_checker import check_single_number, check_multiple_numbers

# Single number check
result = check_single_number("+1234567890", headless=True)

# Multiple numbers check
results = check_multiple_numbers(["+1234567890", "+0987654321"], headless=True)
```

### 4. Direct Selenium Implementation

```python
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Set up headless options
options = Options()
options.add_argument("--headless")  # Key headless argument
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# Create driver
driver = webdriver.Chrome(options=options)

# Use as normal
driver.get("https://web.whatsapp.com")
```

## Setup Process

1. **First-time setup (required once):**
   ```bash
   python setup_login.py
   ```
   This will open a browser window for you to scan the QR code.

2. **Subsequent usage (headless):**
   ```bash
   python headless_demo.py
   ```
   This runs completely in background with no visible windows.

## Benefits of Headless Mode

1. **Resource Efficiency:** Uses less memory and CPU
2. **No UI Interference:** Doesn't interrupt your work
3. **Server Compatibility:** Works on headless servers
4. **Faster Execution:** Slightly faster as no rendering is needed
5. **Automation Friendly:** Perfect for scheduled tasks

## Limitations

1. **Initial Login:** You still need to scan QR code in regular mode first
2. **Debugging:** Harder to debug visual issues
3. **Some Features:** Certain UI-dependent features may not work

## Example Usage

Run the demo script to see headless mode in action:
```bash
python headless_demo.py
```

This will:
1. Start Chrome in background (no visible window)
2. Load WhatsApp Web
3. Check if already logged in
4. Demonstrate number checking
5. Close browser automatically

## Files Modified/Added

- `whatsapp_session_manager.py` - Added headless parameter support
- `enhanced_whatsapp_checker.py` - Updated to support headless mode
- `headless_demo.py` - Demo script showing headless usage
- `headless_example.py` - Additional examples

## Usage Tips

1. Always run `setup_login.py` first to save your WhatsApp session
2. Then use headless mode for all subsequent operations
3. Headless mode is ideal for automated batch processing
4. For debugging, temporarily disable headless mode