import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.CheckoutPage import CheckoutPage
from pageObjects.HomePage import HomePage
from utilities.BaseClass import BaseClass

class Testone(BaseClass):

    def test_e2e(self):

        homePage = HomePage(self.driver)
        checkOutPage = homePage.shopItems()
        # checkOutPage = CheckoutPage(self.driver)
        ListOfProducts = checkOutPage.getItemsList()

        for product in ListOfProducts:
            NameofProduct = product.find_element(By.XPATH, "div/h4/a").text
            if NameofProduct == "Blackberry":
                product.find_element(By.XPATH, "div/button").click()

        # self.driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()
        CheckOutButton = CheckoutPage(self.driver)
        CheckOutButton.getCheckOutButton().click()

        # self.driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()
        FinalCheckButton = CheckoutPage(self.driver)
        FinalCheckButton.getFinalCheckOutButton().click()

        self.driver.find_element(By.ID, 'country').send_keys("Ind")

        self.verifyLinkPresence("India")

        self.driver.find_element(By.LINK_TEXT, "India").click()
        self.driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()
        self.driver.find_element(By.XPATH, "//input[@type='submit']").click()

        CapturingSuccess = self.driver.find_element(By.CLASS_NAME, "alert-success").text
        assert "Success! Thank you!" in CapturingSuccess
        time.sleep(2)