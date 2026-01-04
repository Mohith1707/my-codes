import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

def home_page():
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    driver.maximize_window()

    driver.find_element(By.NAME, "name").send_keys("Name")
    driver.find_element(By.NAME, "email").send_keys("thisisemail@email.com")
    driver.find_element(By.ID, "exampleInputPassword1").send_keys("password")
    driver.find_element(By.ID, "exampleCheck1").click()
    dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
    dropdown.select_by_visible_text("Male")
    driver.find_element(By.XPATH, "//label[contains(.,'Employed')]").click()
    # RadioButton = driver.find_elements(By.XPATH, "//input[@type='radio']")
    # for radio in RadioButton:
    #     if radio.get_attribute("value") == "option2":
    #         radio.click()
    #         assert radio.is_selected()
    #         break
    time.sleep(2)
    driver.find_element(By.NAME, "bday").send_keys("17-07-1999")
    time.sleep(3)
    driver.find_element(By.XPATH, "//input[@class='btn btn-success']").click()
    return driver
