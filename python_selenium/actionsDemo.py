import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("/Users/zhangdong/Downloads/chromedriver-mac-arm64/chromedriver")
driver = webdriver.Chrome(service=service_obj)
# driver.get("https://rahulshettyacademy.com/AutomationPractice/")
#
# actions = ActionChains(driver)
# # Moving the mouse to the middle of an element
# actions.move_to_element(driver.find_element(By.ID, "mousehover")).perform()
# # right click on an element
# actions.context_click(driver.find_element(By.ID, "mousehover")).perform()
# time.sleep(3)
# driver.find_element(By.LINK_TEXT, "Top").click()
# actions.click()
# time.sleep(2)
driver.implicitly_wait(6)
driver.maximize_window()
driver.get("https://fanyi.youdao.com/#/TextTranslate")
driver.find_element(By.CSS_SELECTOR, ".icon.icon-enterprise").click()
windowOpened = driver.window_handles
driver.switch_to.window(windowOpened[1])
print(driver.find_element(By.XPATH, "//span[@class='page-title']").text)

time.sleep(3)
driver.close() # Closes the current window

driver.switch_to.window(windowOpened[0])
print(driver.title)
time.sleep(3)