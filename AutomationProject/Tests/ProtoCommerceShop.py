import time

from selenium.webdriver.common.by import By

from Tests import ProtoCommerceHome

driver = ProtoCommerceHome.home_page()


def shop_page():
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    driver.find_element(By.XPATH, "//a[contains(text(),'Shop')]").click()
    # b = driver.find_element(By.XPATH, "//a[contains(text(),'iphone X')]//ancestor::div[@class='card h-100']//button")
    # b.click()
    listofproducts = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

    for product in listofproducts:
        nameofproduct = product.find_element(By.XPATH, "div/h4/a").text
        if nameofproduct == "iphone X":
            product.find_element(By.XPATH, "div/button").click()

    driver.find_element(By.XPATH, "//a[@class='nav-link btn btn-primary']").click()
    time.sleep(2)
    return driver
