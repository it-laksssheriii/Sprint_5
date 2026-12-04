import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


EMAIL = 'valeriastetsko00123@yandex.ru'
PASSWORD = '123456'


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def registered_user():
    return {'email': EMAIL, 'password': PASSWORD}


@pytest.fixture
def logged_in_driver(driver, registered_user):
    wait = WebDriverWait(driver, 10)
    driver.get(L.LOGIN_URL)
    wait.until(EC.visibility_of_element_located(L.LOGIN_EMAIL_INPUT)).send_keys(registered_user['email'])
    driver.find_element(*L.LOGIN_PASSWORD_INPUT).send_keys(registered_user['password'])
    driver.find_element(*L.LOGIN_SUBMIT_BUTTON).click()
    wait.until(EC.visibility_of_element_located(L.MAIN_ORDER_BUTTON))
    return driver