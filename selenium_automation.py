import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from datetime import datetime
import os
import sys


application_path = os.path.dirname(sys.executable)

now  = datetime.now()
day_month_year =  now.strftime("%d%m%Y" ) #strf cheatsheet

website = "https://www.thesun.co.uk/sport/" 
path = r"F:\chromedriver-win64\chromedriver-win64\chromedriver.exe"

chrome_options = Options()
chrome_options.add_argument("--headless=new")  # This is the key line!
chrome_options.add_argument("--disable-gpu")   # Disable GPU acceleration (recommended)
chrome_options.add_argument("--window-size=1920,1080")  # Set window size

service = Service(executable_path=path)
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.get(website)

# Wait for elements to load
print("Waiting for elements to load...")
time.sleep(10)
containers = driver.find_elements(by="xpath", value='//div[@class = "teaser__copy-container"]')
print(f"Found {len(containers)} containers after waiting!")
#the conatiners store all the div's entire info with the followin xpath
containers = driver.find_elements(by="xpath", value='//div[@class = "teaser__copy-container"]')
titles = []
subtitles = []
links = []
#the iterable traverse theough container to find only yhe headings of the news
for container in containers:
    try:
        title = "No title"
        subtitle = "No subtitle"
        link = "No link"
        try:
            title = container.find_element(By.XPATH, './/span').text
        except NoSuchElementException:
            try:
                title = container.find_element(By.XPATH, './/h3').text
            except NoSuchElementException:
                try:
                    title = container.find_element(By.XPATH, './/h2').text
                except NoSuchElementException:
                    title = "Title not found"
        try:
            subtitle = container.find_element(By.XPATH, './/h3').text
        except NoSuchElementException:
            try:
                subtitle = container.find_element(By.XPATH, './/h2').text
            except NoSuchElementException:
                subtitle = "Subtitle not found"
        try:
            link_element = container.find_element(By.XPATH, './/a')
            link = link_element.get_attribute("href")
        except NoSuchElementException:
            link = "Link not found"
        

        if link != "link not found" and title != "Title not found":
            titles.append(title)
            subtitles.append(subtitle)
            links.append(link)



    except Exception as e:
        print(f"Skipping a container due to error: {e}")
        continue 



if titles:
    my_dict = {'title': titles, 'subtitle': subtitles, 'link': links}
    df_headlines = pd.DataFrame(my_dict)
    file_name = f'headline-{day_month_year}.csv'
    final_path = os.path.join(application_path, file_name)
    df_headlines.to_csv(final_path, index=False)
    print(f"Success! CSV file created with {len(titles)} articles.")
else:
    print("No articles were found with valid data.")

driver.quit()


