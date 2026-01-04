from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    driver = p.chromium.launch(headless=False)
    context = driver.new_context()
    page = context.new_page()
    page.goto("https://demo.automationtesting.in/Selectable.html")
    # Mouse Actions
    # To hover
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").hover()
    # To Click
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").click()
    # To Double-Click
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").dblclick()
    # To click right button
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").click(button='right')
    # To click Left button
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").click(button='left')
    # To perform Shift click
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").click(modifiers=["Shift"])
    # Keyboard Actions
    page.wait_for_selector("//a[contains(text(),'SwitchTo')]").press("A")
    # We can follow the above for all A-Z, 0-9, F1-F12, Special Characters, ArrowKeys, PageUp, PageDown, Enter, Control
    