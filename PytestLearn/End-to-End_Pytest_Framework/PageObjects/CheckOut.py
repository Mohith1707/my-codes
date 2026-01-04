from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from Utils.BrowserUtils import Browser_Utils


class CheckoutPage(Browser_Utils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkoutbutton = (By.XPATH, "//button[@class='btn btn-success']")
        self.entercountry = (By.ID, 'country')
        self.country = (By.LINK_TEXT, "India")
        self.checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit = (By.XPATH, "//input[@type='submit']")
        self.success = (By.CLASS_NAME, "alert-success")

    def final_CheckOut(self, countryName):
        self.driver.find_element(*self.checkoutbutton).click()
        self.driver.find_element(*self.entercountry).send_keys(countryName)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country))
        self.driver.find_element(*self.country).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit).click()

    def assertion(self):
        capturingSuccess = self.driver.find_element(*self.success).text
        assert "Success! Thank you!" in capturingSuccess
