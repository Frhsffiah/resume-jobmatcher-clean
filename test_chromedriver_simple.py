# test_chromedriver_simple.py
from selenium import webdriver
import time

def test():
    """Simple test to verify ChromeDriver works"""
    
    # Your chromedriver path
    chromedriver_path = r"C:\chromedriver-win64\chromedriver.exe"
    
    print("Testing ChromeDriver...")
    print(f"Path: {chromedriver_path}")
    
    try:
        # Initialize Chrome
        driver = webdriver.Chrome(executable_path=chromedriver_path)
        
        print("✓ Chrome launched successfully!")
        
        # Test with Google
        driver.get("https://www.google.com")
        time.sleep(2)
        print(f"✓ Loaded Google. Title: {driver.title}")
        
        # Test with JobStreet
        print("\nTesting JobStreet...")
        driver.get("https://www.jobstreet.com.my")
        time.sleep(3)
        print(f"✓ Loaded JobStreet. Title: {driver.title}")
        
        # Take screenshot
        driver.save_screenshot("test_success.png")
        print("✓ Screenshot saved: test_success.png")
        
        # Close browser
        driver.quit()
        print("\n✓ All tests passed! You can run the main scraper now.")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        print("\nTROUBLESHOOTING:")
        print("1. Make sure Chrome is installed")
        print("2. Close all Chrome windows and try again")
        print("3. Download ChromeDriver from: https://chromedriver.chromium.org/")
        print("4. Make sure the path is correct")

if __name__ == "__main__":
    test()