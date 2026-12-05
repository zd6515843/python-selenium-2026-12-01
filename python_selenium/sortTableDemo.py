import time

from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
options.add_argument("--start-maximized")
options.add_argument("--headless")
options.add_argument("--ignore-certificate-errors")
driver = webdriver.Chrome(options=options)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
fruits = driver.find_elements(By.XPATH, "//tbody/tr/td[1]")
browserSortedList=[]
for f in fruits:
    browserSortedList.append(f.text)
list_browser = browserSortedList.copy()
print(f"list_browser: {list_browser}")
browserSortedList.sort()
print(f"sorted list: {browserSortedList}")
time.sleep(1)
assert list_browser == browserSortedList

test_list1 = ["a","c","b"]
test_list2 = test_list1.copy()
test_list1.sort()
print(f"test_list1: {test_list1}") # test_list1: ['a', 'b', 'c']
print(f"test_list2: {test_list2}") # test_list2: ['a', 'c', 'b']

test_list1 = ["a","c","b"]
test_list2 = test_list1
test_list1.sort()
print(f"test_list1: {test_list1}") # test_list1: ['a', 'b', 'c']
print(f"test_list2: {test_list2}") # test_list2: ['a', 'b', 'c']