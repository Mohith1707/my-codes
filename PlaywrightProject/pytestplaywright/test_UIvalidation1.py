
from playwright.sync_api import Page, expect


def test_validation(page: Page):
    # page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    # page.get_by_label("Username:").fill("rahulshettyacademy")
    # page.get_by_label("Password:").fill("learning")
    # page.get_by_role("combobox").select_option("teach")
    # page.get_by_role("button", name="Sign In").click()
    page.goto("https://rahulshettyacademy.com/angularpractice/shop")
    iPhoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iPhoneProduct.get_by_role("button").click()
    BlackberryProduct = page.locator("app-card").filter(has_text="Blackberry")
    BlackberryProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_multipleWindows(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newpageinfo:
        page.get_by_role("link", name="Free Access to").click()
        new_page = newpageinfo.value
        emailText = new_page.locator(".red").text_content()
        print(emailText)
        words = emailText.split("at")
        emailName = words[1].strip().split(" ")[0]
        print(emailName)
        assert emailName == "mentor@rahulshettyacademy.com"
