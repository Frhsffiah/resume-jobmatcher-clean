# view_jobstreet_page.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

CHROMEDRIVER_PATH = r"C:\chromedriver-win64\chromedriver.exe"

options = Options()
options.add_argument("--window-size=1920,1080")

service = Service(CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

print("Opening JobStreet...")
driver.get("https://www.jobstreet.com.my/en/internship-jobs?key=software+engineer+intern")
time.sleep(5)

print(f"\nPage Title: {driver.title}")
print(f"Current URL: {driver.current_url}")

# Take full screenshot
driver.save_screenshot("jobstreet_page_view.png")
print("Screenshot saved: jobstreet_page_view.png")

# Get some page info
page_source = driver.page_source
print(f"\nPage size: {len(page_source)} characters")
print(f"Contains 'intern': {'intern' in page_source.lower()}")
print(f"Contains 'job': {'job' in page_source.lower()}")

# Look for common elements
print("\nLooking for job elements...")
elements = driver.find_elements("tag name", "article")
print(f"Found {len(elements)} <article> elements")

if elements:
    print("\nFirst article element text (first 200 chars):")
    print(elements[0].text[:200])

driver.quit()

print("\n✅ Check the screenshot to see what JobStreet page looks like")