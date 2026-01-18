# test_your_chromedriver.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

def test():
    """Test your specific ChromeDriver path"""
    
    # YOUR PATH
    chromedriver_path = r"C:\chromedriver-win64\chromedriver"
    
    print("Testing your ChromeDriver...")
    print(f"Path: {chromedriver_path}")
    
    # Check if file exists
    import os
    if not os.path.exists(chromedriver_path):
        print(f"❌ File not found: {chromedriver_path}")
        
        # Try with .exe
        chromedriver_path = r"C:\chromedriver-win64\chromedriver.exe"
        if os.path.exists(chromedriver_path):
            print(f"✅ Found: {chromedriver_path}")
        else:
            print("❌ ChromeDriver not found. Using auto-detection...")
            chromedriver_path = None
    
    try:
        # Setup options
        options = Options()
        options.add_argument("--disable-blink-features=AutomationControlled")
        
        if chromedriver_path:
            # Use your path
            service = Service(executable_path=chromedriver_path)
            driver = webdriver.Chrome(service=service, options=options)
            print(f"✅ ChromeDriver loaded from your path!")
        else:
            # Auto-detection
            driver = webdriver.Chrome(options=options)
            print(f"✅ ChromeDriver auto-detected!")
        
        # Test
        driver.get("https://www.google.com")
        time.sleep(2)
        print(f"✅ Page loaded: {driver.title}")
        
        # Test JobStreet
        print("\nTesting JobStreet...")
        driver.get("https://www.jobstreet.com.my")
        time.sleep(3)
        print(f"✅ JobStreet loaded: {driver.title}")
        
        # Close
        driver.quit()
        print("\n✅ All tests passed! You can run the main scraper.")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        
        # Try without path
        print("\nTrying auto-detection only...")
        try:
            driver = webdriver.Chrome()
            print("✅ Chrome launched with auto-detection!")
            driver.quit()
            return True
        except Exception as e2:
            print(f"❌ Auto-detection also failed: {e2}")
            return False

if __name__ == "__main__":
    test()