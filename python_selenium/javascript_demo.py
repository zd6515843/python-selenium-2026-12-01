import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

options = Options()
options.page_load_strategy = 'eager'  # 只等 DOM 加载完，加快执行速度
options.add_argument("headless") # 无头模式
options.add_argument("--ignore-certificate-errors") #忽略certificate-errors

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
time.sleep(5)
driver.get_screenshot_as_file("screen.png")