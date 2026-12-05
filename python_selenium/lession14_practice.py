from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

options = Options()
options.page_load_strategy = 'eager'  # 只等 DOM 加载完，加快执行速度
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "Free Access to InterviewQues/ResumeAssistance/Material").click()

windowsOpened = driver.window_handles
driver.switch_to.window(windowsOpened[1])
email = driver.find_element(By.LINK_TEXT,"mentor@rahulshettyacademy.com").text
driver.close()

driver.switch_to.window(windowsOpened[0])
driver.find_element(By.ID, "username").send_keys(email)
driver.find_element(By.ID, "password").send_keys("password")
driver.find_element(By.ID, "terms").click()
driver.find_element(By.ID, "signInBtn").click()

wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "alert-danger")))

assert driver.find_element(By.CLASS_NAME, "alert-danger").text == "Incorrect username/password."

frame_element = driver.find_element(By.CLASS_NAME, "frame")
driver.switch_to.frame("frame id or frame name")
# do something within frame
driver.switch_to.default_content()
# do something within default page