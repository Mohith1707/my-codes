from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    # driver.wait_for_selector('input[name = "username"]').type('Admin')
    driver.wait_for_selector('//input[@name = "username"]').type('Admin')
    # driver.wait_for_selector('input[name = "password"]').type('admin123')
    driver.wait_for_selector('//input[@name = "password"]').type('admin123')
    # driver.wait_for_selector('button[type = "submit"]').click()
    driver.wait_for_selector('//button[@type = "submit"]').click()
    # driver.wait_for_selector('//p[text() = "Forgot your password? "]').click()
    driver.wait_for_selector().click()
    driver.wait_for_timeout(3000)
