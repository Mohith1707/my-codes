from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto("https://demo.automationtesting.in/Register.html")
    # driver.wait_for_selector("//input[@value='Male']").check()
    radio = driver.wait_for_selector("//input[@value='Male']")
    radio.click()
    if radio.is_checked():
        print("Radio button is selected")
    else:
        print("Radio button is not selected")
    checkbox = driver.wait_for_selector("//input[@value='Cricket']")
    checkbox.click()
    if checkbox.is_checked():
        print("Check box is selected")
    else:
        print("Checkbox is not selected")
    driver.wait_for_timeout(2000)
    