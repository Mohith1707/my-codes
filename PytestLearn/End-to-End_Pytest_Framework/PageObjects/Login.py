from selenium.webdriver.common.by import By

from PageObjects.Shop import ShopPage
from Utils.BrowserUtils import Browser_Utils


class LoginPage(Browser_Utils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.user_name = (By.ID, "username")
        self.password = (By.ID, "password")
        self.sign_in_button = (By.ID, "signInBtn")

    def login(self, username, password):
        self.driver.find_element(*self.user_name).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.sign_in_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page
