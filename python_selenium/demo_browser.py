import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Chrome driver service Selenium 160 chrome driver
# 如果你使用的是 Selenium 4.6 及以上版本：会自动下载chrome driver

# 如果需要手动下载driver那么需要在Service中提供driver文件的路径
# service_obj = Service("/Users/zhangdong/Downloads/chromedriver-mac-arm64/chromedriver")
# driver = webdriver.Chrome(service=service_obj)

driver = webdriver.Chrome() # 如果不需要手动提供路径 就用这一行代码就可以了
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
print(driver.title)
print(driver.current_url)









time.sleep(1)