import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
book =  openpyxl.load_workbook('/Users/zhangdong/20260929-Playwright-python-study/PythonProjects/PythonBasics_01/test2.xlsx')
sheet = book.active
cell = sheet.cell(row=2, column=2)
print(cell.value)
sheet.cell(row=5, column=1).value = "test123"
print(sheet.cell(row=5, column=1).value)
print(sheet.max_row)
print(sheet.max_column)
print(sheet['A4'].value)

# 通过button上传文件的固定写法
file_path = "/users/abc/download.xlsx"

file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']") # 这里必须是type='file'
file_input.send_keys(file_path)