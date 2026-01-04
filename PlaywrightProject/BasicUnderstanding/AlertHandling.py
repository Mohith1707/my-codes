from playwright.sync_api import sync_playwright

# alert_text = []
#
#
# def handling_dialog(dialog):
#     alert_message = dialog.message
#     alert_text.append(alert_message)
#     dialog.accept()


def edit_dialog(dialog):
    dialog.accept("Hello Mohith! Great to see")


with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto("https://demo.automationtesting.in/Alerts.html")
    # driver.wait_for_selector("//div[@id='OKTab']//child::button").click()
    # driver.wait_for_selector("//a[@href='#CancelTab']").click()
    # driver.wait_for_timeout(2000)
    # driver.on('dialog', lambda dialog: dialog.accept())
    # driver.on("dialog", handling_dialog)
    # driver.wait_for_selector("//div[@id='CancelTab']").click()
    # driver.wait_for_timeout(2000)
    # print(alert_text[0])
    driver.wait_for_selector("//a[@href='#Textbox']").click()
    driver.wait_for_timeout(1000)
    driver.on('dialog', edit_dialog)
    driver.wait_for_selector("//button[@class='btn btn-info']").click()
    driver.wait_for_timeout(2000)
