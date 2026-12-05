import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

options = webdriver.ChromeOptions()
options.add_argument("start-maximized")
driver = webdriver.Chrome(options=options)
driver.get("https://rahulshettyacademy.com/angularpractice/")

# Shop link click
driver.find_element(By.LINK_TEXT, "Shop").click()

# click iphoneX Add button
products = driver.find_elements(By.CSS_SELECTOR, "app-card-list app-card")
for product in products:
    if product.find_element(By.CSS_SELECTOR, "h4 a").text == "iphone X":
        product.find_element(By.CSS_SELECTOR, "button").click()
# Checkout click
driver.find_element(By.CSS_SELECTOR, ".btn-primary").click()

# submit click
driver.find_element(By.CSS_SELECTOR, ".btn-success").click()
# input Chi
driver.find_element(By.ID, "country").send_keys("Chi")
# click drop down
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[text()='China']"))).click()

# click checkbox
driver.find_element(By.CSS_SELECTOR, ".checkbox.checkbox-primary").click()
# click Purchase button
driver.find_element(By.CSS_SELECTOR, ".btn.btn-success.btn-lg").click()
# Print Success message
print(driver.find_element(By.CLASS_NAME, "alert-success").text)