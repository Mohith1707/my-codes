from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    try:
        driver = p.chromium.launch(headless=False)
        context = driver.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()
        page.goto("https://demo.automationtesting.in/Selectable.html")
        page.wait_for_load_state('domcontentloaded', timeout=0)
        elements = page.query_selector_all('a')
        print(len(elements))
        for element in elements:
            print(element.get_attribute('href'))
        page.wait_for_timeout(2000)
    except Exception as e:
        print(str(e))
    finally:
        print('Execute Forever')
