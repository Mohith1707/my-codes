import time
from Tests import SauceLogin

# from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = SauceLogin.get_chrome_driver()
driver.get("https://www.saucedemo.com/inventory.html")
print(driver.title)
driver.maximize_window()
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//div[@class='app_logo']")))
select = Select(driver.find_element(By.XPATH, "//select[@class='product_sort_container']"))
select.select_by_visible_text("Price (low to high)")
time.sleep(2)
product_view = driver.find_element(By.XPATH, "//div[contains(text(),'Sauce Labs Bike Light')]")
product_view.click()
driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")
driver.quit()