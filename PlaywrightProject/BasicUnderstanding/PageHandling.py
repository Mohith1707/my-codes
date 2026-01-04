from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False)
    context = driver.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()
    page.goto("https://demo.automationtesting.in/Windows.html")
    page.wait_for_load_state('domcontentloaded', timeout=5000)
    page.wait_for_selector("//button[contains(text(),'    click   ')]").click()
    page.wait_for_timeout(3000)
    total_pages = context.pages
    print(len(total_pages))
    for pages in total_pages:
        print(pages)
    print(page.title())
    new_page = total_pages[1]
    new_page.bring_to_front() # Switching to New Page
    page.wait_for_timeout(2000)
    print(new_page.title())
    new_page.close()
    page.bring_to_front() # Switching to main page
    page.wait_for_timeout(2000)
    driver.close()
