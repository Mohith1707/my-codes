from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto('https://www.google.com/')
    print('Chrome successfully initiated')
    print(driver.title())
    driver.wait_for_timeout(3000)
    driver.close()
