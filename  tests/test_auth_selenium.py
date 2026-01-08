from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://localhost:5000")

login = driver.find_element(By.ID, "login")
password = driver.find_element(By.ID, "password")
button = driver.find_element(By.TAG_NAME, "button")

login.send_keys("admin")
password.send_keys("1234")
button.click()

time.sleep(2)

assert "home" in driver.current_url
driver.quit()
