import json

import pytest

from pageObjects.login import LoginPage

test_data_path = './data/test_e2e_framework.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    user_list = test_data['user_list']


@pytest.mark.parametrize('user_info', user_list)
def test_e2e(browserInstance, user_info):
    driver = browserInstance
    username = user_info["userEmail"]
    password = user_info["userPassword"]

    # login
    loginPage = LoginPage(driver)
    shopPage = loginPage.login(username, password)

    shopPage.add_product_to_cart("iphone X")
    checkoutConfirmPage = shopPage.goToCart()

    checkoutConfirmPage.checkout_confirm()
    checkoutConfirmPage.enter_delivery_address("Chi")
    checkoutConfirmPage.verify_message()

def test_fail():
    assert 1 == 2, "Test fail log output"