import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.flipkart.com/")
driver.maximize_window()
driver.implicitly_wait(10)

fashion_items = driver.find_elements(By.XPATH, "//div[@class='YBLJE4']")
print(len(fashion_items))
for item in fashion_items:
    if item.text == "Fashion":
        item.click()
        break
time.sleep(5)

inside_fashion_items = driver.find_elements(By.CSS_SELECTOR, "._1BJVlg")
print(len(inside_fashion_items))
for item in inside_fashion_items:
    if item.text == "Men's Top Wear":
        item.click()
        break
time.sleep(5)
