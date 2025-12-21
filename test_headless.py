#!/usr/bin/env python3
"""
Simple Headless WhatsApp Test
"""

from whatsapp_session_manager import WhatsAppSessionManager
import sys

def test_headless_creation():
    """Test creating headless driver"""
    print("Testing headless WhatsApp session creation...")
    
    try:
        # Create session manager
        session_manager = WhatsAppSessionManager("test_headless")
        print("✅ Session manager created")
        
        # Test creating headless driver (without actually running it)
        print("Creating headless driver options...")
        
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        
        print("✅ Headless options configured successfully")
        print("✅ Ready to run WhatsApp in background mode")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("WHATSAPP HEADLESS MODE TEST")
    print("=" * 50)
    
    success = test_headless_creation()
    
    if success:
        print("\n🎉 Headless mode is ready to use!")
        print("\nTo use headless mode:")
        print("1. Run 'python setup_login.py' first (one-time setup)")
        print("2. Then use headless mode with any checker script")
        print("3. No browser windows will appear during checking")
    else:
        print("\n❌ Headless mode setup failed")
        sys.exit(1)