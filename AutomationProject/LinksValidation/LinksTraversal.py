from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
wait = WebDriverWait(driver, 10)
all_links = wait.until(expected_conditions.presence_of_all_elements_located((By.XPATH, "//a")))
all_hrefs = [link.get_attribute('href') for link in all_links]

for href in all_hrefs:
    driver.get(href)
    wait.until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))
    body_text = driver.find_element(By.TAG_NAME, "body").text.strip()

    if body_text:
        print(f"content found in page {href}")
    else:
        print(f"no content found in page {href}")

driver.quit()
