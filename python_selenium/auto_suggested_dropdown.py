import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("/Users/zhangdong/Downloads/chromedriver-mac-arm64/chromedriver")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

driver.find_element(By.ID, "autosuggest").send_keys("Ind")
time.sleep(2)
countries = driver.find_elements(By.CSS_SELECTOR, ".ui-menu-item a")
print(len(countries))
for country in countries:
    if country.text == "India":
        country.click()
        break
# 因为页面已经加载完 通过输入动态加载的dropdown选择之后 通过下面这行代码获取不到对应元素的text
# print(driver.find_element(By.ID, "autosuggest").text) # 空白
print(driver.find_element(By.ID, "autosuggest").get_attribute("value")) # 这种方式可以获取到
assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"

"""
checkboxes = driver.find_element(By.CSS, "input[type='checkbox']")
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break
    
radios = driver.find_element(By.CSS, "input[type='radio']")
for radio in radios:
    if radio.get_attribute("value") == "radio2":
        radio.click()
        assert radio.is_selected()
        break    

"""