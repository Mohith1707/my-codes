import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.find_element(By.ID, "autosuggest").send_keys("ind")
time.sleep(2)
list_of_countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(list_of_countries))
for country in list_of_countries:
    if country.text == "India":
        country.click()
        break
time.sleep(2)
assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"
