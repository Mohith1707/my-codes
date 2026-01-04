from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto('https://demo.automationtesting.in/')
    driver.wait_for_selector('#email').type('sampletext@gmail.com')
    driver.wait_for_selector('#enterimg').click()
    driver.wait_for_timeout(3000)
