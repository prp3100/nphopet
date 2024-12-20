from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time


options = Options()
options.add_argument('--headless')  
options.add_argument('--disable-gpu')
service = Service('path_to_chromedriver')  

driver = webdriver.Chrome(service=service, options=options)


url = "https://www.tradingview.com/symbols/XAUUSD/"
driver.get(url)
time.sleep(5)  


price_element = driver.find_element(By.CLASS_NAME, "tv-symbol-price-quote__value")
price = price_element.text

print(f"Current Price: {price}")

driver.quit()
