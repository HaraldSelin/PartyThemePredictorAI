import json
import os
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
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Initialize WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)


if os.path.exists("descriptions.json"):
    with open("descriptions.json", "r", encoding="utf-8") as json_file:
        try:
            descriptions = json.load(json_file)  
        except json.JSONDecodeError:
            descriptions = [] 
else:
    descriptions = [] 

with open("urls.txt", "r") as file:
    for line in file:
        event_url = line.strip()
        if not event_url:
            continue

        driver.get(event_url)

        time.sleep(5)

        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        try:
            see_more_button = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'See more')]"))
            )

            driver.execute_script("arguments[0].scrollIntoView(true);", see_more_button)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", see_more_button)
            time.sleep(3)

            print(f"Successfully clicked 'See More' for {event_url}.")

        except Exception:
            print(f"'See More' button not found for {event_url}. Skipping.")

        soup = BeautifulSoup(driver.page_source, "html.parser")
        description_div = soup.find("div", class_="x1ni5s2d")

        if description_div:
            event_description = description_div.text.strip()
            print(f"Extracted description: {event_description[:100]}...")
            descriptions.append({"description": event_description})
        else:
            print(f"No description found for {event_url}.")

driver.quit()

with open("descriptions.json", "w", encoding="utf-8") as json_file:
    json.dump(descriptions, json_file, ensure_ascii=False, indent=4)

print("All descriptions saved to descriptions.json.")
