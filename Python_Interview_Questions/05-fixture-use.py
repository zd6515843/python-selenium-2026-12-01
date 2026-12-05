import pytest
from selenium import webdriver


@pytest.fixture
def browserSetup():
    driver = webdriver.Chrome()
    print("browserSetup start")

    yield driver
    print("browserSetup end")
    driver.close()

def test_case(browserSetup):
    print("test case start")