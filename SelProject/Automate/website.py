import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
time.sleep(2)
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("hi@124578")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("hi@124578")
# driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()
