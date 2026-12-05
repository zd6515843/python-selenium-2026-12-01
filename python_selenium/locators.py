import time

from selenium import webdriver
from selenium.webdriver.common import by
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome() # 如果不需要手动提供路径 就用这一行代码就可以了
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# ID NAME Xpath CssSelector Classname linkText
driver.find_element(By.NAME, "email").send_keys("email test")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("666")
driver.find_element(By.ID, "exampleCheck1").click()

# Xpath - //tagname[attribute='value'] -> ////input[@type='submit']
# driver.find_element(By.CSS_SELECTOR, ".btn.btn-success").click() #CSS

driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("wowPlayer")
driver.find_element(By.XPATH, "//input[@type='submit']").click() #Xpath
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
assert "Success" in message

driver.find_element(By.XPATH, "(//input[@name='name'])[2]").clear()
driver.find_element(By.XPATH, "(//input[@name='name'])[2]").send_keys("Hey~")
# driver.find_element(By.LINK_TEXT, "abc").click() # 这种用法只能用在link上
time.sleep(2)
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
# dropdown.select_by_value("option1") # 方式1
dropdown.select_by_index(1) # 方式2
time.sleep(2)
dropdown.select_by_visible_text("Male")# 方式3
time.sleep(2)