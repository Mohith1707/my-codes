import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.NAME, "name").send_keys("MyName")
time.sleep(2)
driver.find_element(By.NAME, "email").send_keys("abcd@gmail.com")
time.sleep(2)
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
time.sleep(2)
driver.find_element(By.ID, "exampleCheck1").click()
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Male")
time.sleep(2)
driver.find_element(By.ID, "inlineRadio2").click()
time.sleep(2)
driver.find_element(By.NAME, "birthday").send_keys("17-07-1999")
time.sleep(2)
driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(2)
notification = driver.find_element(By.CLASS_NAME, "alert-success").text
print(notification)
assert "Success" in notification
