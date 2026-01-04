from selenium.webdriver.common.by import By

from PageObjects.CheckOut import CheckoutPage
from Utils.BrowserUtils import Browser_Utils


class ShopPage(Browser_Utils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href*='shop']")
        self.products_list = (By.XPATH, "//div[@class='card h-100']")
        self.goto_cart = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_items_to_cart(self, product_name):

        self.driver.find_element(*self.shop_link).click()
        ListOfProducts = self.driver.find_elements(*self.products_list)

        for product in ListOfProducts:
            NameofProduct = product.find_element(By.XPATH, "div/h4/a").text
            if NameofProduct == "product_name":
                product.find_element(By.XPATH, "div/button").click()

    def navigate_to_cart(self):
        self.driver.find_element(*self.goto_cart).click()
        checkout_page = CheckoutPage(self.driver)
        return checkout_page
