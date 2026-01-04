import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions



driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

driver.find_element(By.CLASS_NAME, "search-keyword").send_keys("ber")
time.sleep(2)
search_results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count = len(search_results)
assert count > 0
for result in search_results:
    result.find_element(By.XPATH, "div/button").click()

driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text() ='PROCEED TO CHECKOUT']").click()

prices = driver.find_elements(By.XPATH, "//td[5]/p")

sum = 0
for price in prices:
    sum = sum + int(price.text)

print(sum)

TotalValue = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)

assert sum == TotalValue

driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

reducedAmount = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)

print(reducedAmount)

assert TotalValue > reducedAmount

