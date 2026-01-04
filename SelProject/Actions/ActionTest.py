from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/AutomationPractice/#/")
driver.maximize_window()
action = ActionChains(driver)
# Mouse Actions
# To perform Hover action
action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()
# T0 perform right click
# action.context_click(driver.find_element(By.LINK_TEXT, "Top")).perform()
# To perform left click
action.context_click(driver.find_element(By.LINK_TEXT, "Reload")).click().perform()
# To perform double click
# action.double_click()
# To perform drag and drop
# action.drag_and_drop()
# To perform click and hold
# action.click_and_hold()

# Keyboard Actions
# action.send_keys(Keys.CONTROL, 'a')
# action.send_keys(Keys.ARROW_DOWN).perform()
# action.send_keys(Keys.TAB).perform()