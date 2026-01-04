from selenium import webdriver
from selenium.webdriver.common.by import By

browserSortedList = []
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

# click on the item
driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
# collect the items and store in list => browserSortedList
veggieWebElements = driver.find_elements(By.XPATH, "//tr//td[1]")
for element in browserSortedList:
    browserSortedList.append(element.text)

originalBrowserSortedList = browserSortedList.copy()
# sort the browserSortedList and store in new list => newSortedList
browserSortedList.sort()
# compare the browserSortedList with the newSortedList
assert browserSortedList == originalBrowserSortedList
