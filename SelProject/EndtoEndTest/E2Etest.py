import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()

ListOfProducts = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

for product in ListOfProducts:
    NameofProduct = product.find_element(By.XPATH, "div/h4/a").text
    if NameofProduct == "Blackberry":
        product.find_element(By.XPATH, "div/button").click()

driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()

driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()

driver.find_element(By.ID, 'country').send_keys("Ind")

wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))
driver.find_element(By.LINK_TEXT, "India").click()
driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.XPATH, "//input[@type='submit']").click()

CapturingSuccess = driver.find_element(By.CLASS_NAME, "alert-success").text
assert "Success! Thank you!" in CapturingSuccess
time.sleep(2)
driver.close()
