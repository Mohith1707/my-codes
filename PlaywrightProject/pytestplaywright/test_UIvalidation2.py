
from playwright.sync_api import Page, expect


def test_validations(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()


def test_placeholder(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("example@ex.com")
    page.get_by_placeholder("enter your passsword").fill("thisispassword")


def test_alertHandling(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Confirm")
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()


def test_framesHandling(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link", name="All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers")


def test_webtable(page: Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            PriceColName = index
            break   

    Ricerow = page.locator("tr").filter(has_text="Rice")
    expect(Ricerow.locator("td").nth(PriceColName)).to_have_text("37")
