from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
options.add_argument("--headless")
options.add_argument("--ignore-certificate-errors")
driver = webdriver.Chrome(options=options)

# alert = driver.switch_to.alert
# alert.accept()
# alert.dismiss()
# alert.text

# windowsOpened = driver.window_handles
# driver.switch_to.window(windowsOpened[1])


print("list2 = list1.copy()")
list1 = [1, 3, 2]
list2 = list1.copy() # 不指向相同引用 不互相影响
list1.sort()
print(f"list1: {list1}")
print(f"list2: {list2}")

print("list2 = list1")
list1 = [1, 3, 2]
list2 = list1 # 指向相同引用 互相影响
list2.sort()
print(f"list1: {list1}")
print(f"list2: {list2}")

# 上传文件固定写法
file_path = "users/xx/xx.xlsx"
file_input_button = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
file_input_button.send_keys(file_path)