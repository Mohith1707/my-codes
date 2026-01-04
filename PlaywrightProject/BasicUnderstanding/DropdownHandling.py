from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False).new_page()
    driver.goto('https://demo.automationtesting.in/')
    driver.wait_for_selector('#email').type('sample@gmail.com')
    driver.wait_for_selector('#enterimg').click()
    # dropdown = driver.query_selector('//select[@id = "Skills"]')
    # dropdown.select_option(label='Python')
    driver.wait_for_load_state('domcontentloaded', timeout=5000)
    # driver.wait_for_selector('select',state='visible',timeout=5000)
    driver.select_option('//select[@id = "Skills"]', label='Python')
    driver.wait_for_timeout(3000)
