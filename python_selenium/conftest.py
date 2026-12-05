import os

import pytest
from selenium import webdriver

driver = None


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome")


@pytest.fixture
def browserInstance(request):
    global driver
    browser = request.config.getoption("--browser_name")
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("start-maximized")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(10)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver  # before test function execution
    driver.close()  # post your test function execution


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test
    :param item:
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extras', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            drv = item.funcargs.get("browserInstance")
            if drv is not None:
                reports_dir = os.path.join(os.getcwd(), 'report')

                # 期望文件名：用例文件名(去.py) + 参数，例如 test_e2e_framework[user_info0].png
                path_part, _, test_part = report.nodeid.partition("::")
                file_base = os.path.splitext(os.path.basename(path_part))[0]
                import re
                m = re.search(r'\[.*\]', test_part)
                params = m.group(0) if m else ''
                # safe_name = file_base + params
                safe_name = file_base + '.' + test_part  # -> test_e2e_framework.test_e2e[user_info0]

                file_name = os.path.join(reports_dir, safe_name + ".png")
                os.makedirs(reports_dir, exist_ok=True)
                print("file name is " + file_name)
                try:
                    ok = drv.get_screenshot_as_file(file_name)
                    if not ok:
                        print("截图未生成: " + file_name)
                except Exception as e:
                    print("截图异常: " + str(e))
                else:
                    if os.path.exists(file_name):
                        import base64
                        with open(file_name, "rb") as f:
                            img_b64 = base64.b64encode(f.read()).decode("utf-8")
                        html = (
                                   '<div><img src="data:image/png;base64,%s" '
                                   'alt="screenshot" style="width:304px;height:228px;'
                                   'onclick="window.open(this.src)" align="right"/></div>'
                               ) % img_b64
                        extra.append(pytest_html.extras.html(html))
                        report.extras = extra


def _capture_screenshot(file_name):
    ok = driver.get_screenshot_as_file(file_name)
    if not ok:
        print("截图未生成:", file_name)
