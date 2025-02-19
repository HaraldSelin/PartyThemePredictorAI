from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

# Set up Selenium options
options = Options()
options.add_argument("--headless")  # Runs in the background
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Initialize WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# Load the Facebook Event page
event_url = "https://www.facebook.com/events/593902173620196"
driver.get(event_url)

# Wait for the page to load
time.sleep(5)

# Scroll down to make sure all elements load
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

try:
    # Locate the "See More" button using a flexible XPath
    see_more_button = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'See more')]"))
    )

    # Scroll to the button to ensure visibility
    driver.execute_script("arguments[0].scrollIntoView(true);", see_more_button)
    time.sleep(1)

    # Click the button using JavaScript
    driver.execute_script("arguments[0].click();", see_more_button)
    time.sleep(3)  # Wait for content to expand

    print("Successfully clicked 'See More'!")
except Exception as e:
    print("'See More' button not found or could not be clicked.")

# Get updated page source and parse it
soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

# Find the event description (update the class if necessary)
description_div = soup.find("div", class_="x1ni5s2d")  # Replace with correct class

# Print the full event description
if description_div:
    print("Full Event Description:\n", description_div.text.strip())
else:
    print("Event description not found.")
