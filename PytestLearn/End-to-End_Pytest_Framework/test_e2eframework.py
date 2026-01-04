import json

import pytest

from PageObjects.Login import LoginPage

testdata_path = 'TestData/test_e2eframework.json'
with open(testdata_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]


@pytest.mark.parametrize("testlist_item", test_list)
def test_e2eDesign(browserInvocation, testlist_item):
    driver = browserInvocation
    login_page = LoginPage(driver)
    shop_page = login_page.login(testlist_item["username"], testlist_item["password"])
    shop_page.add_items_to_cart(testlist_item["product_name"])
    checkout_page = shop_page.navigate_to_cart()
    checkout_page.final_CheckOut("Ind")
    checkout_page.assertion()
