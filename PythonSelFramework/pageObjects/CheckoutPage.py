from selenium.webdriver.common.by import By


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

    # self.driver.find_elements(By.XPATH, "//div[@class='card h-100']")

    itemsList = (By.XPATH, "//div[@class='card h-100']")
    checkOutButton = (By.CSS_SELECTOR, "a[class*='btn-primary']")
    finalCheckOutButton = (By.XPATH, "//button[@class='btn btn-success']")

    def getItemsList(self):
        return self.driver.find_elements(*CheckoutPage.itemsList)

    def getCheckOutButton(self):
        return self.driver.find_element(*CheckoutPage.checkOutButton)

    def getFinalCheckOutButton(self):
        return self.driver.find_element(*CheckoutPage.finalCheckOutButton)