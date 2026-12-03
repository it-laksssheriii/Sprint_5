import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L
from generators import USER_NAME, generate_email, generate_password


class TestRegistration:

    # Успешная регистрация: после неё открывается страница входа
    def test_successful_registration_opens_login_page(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(L.REGISTER_URL)

        wait.until(EC.visibility_of_element_located(L.REGISTER_NAME_INPUT)).send_keys(USER_NAME)
        wait.until(EC.visibility_of_element_located(L.REGISTER_EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(L.REGISTER_PASSWORD_INPUT)).send_keys(generate_password())
        wait.until(EC.element_to_be_clickable(L.REGISTER_SUBMIT_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(L.LOGIN_PAGE_TITLE)).is_displayed()

    # Пароль короче 6 символов (1 и 5 символов): появляется ошибка
    @pytest.mark.parametrize('password_length', [1, 5])
    def test_registration_with_short_password_shows_error(self, driver, password_length):
        wait = WebDriverWait(driver, 10)
        driver.get(L.REGISTER_URL)

        wait.until(EC.visibility_of_element_located(L.REGISTER_NAME_INPUT)).send_keys(USER_NAME)
        wait.until(EC.visibility_of_element_located(L.REGISTER_EMAIL_INPUT)).send_keys(generate_email())
        wait.until(EC.visibility_of_element_located(L.REGISTER_PASSWORD_INPUT)).send_keys(generate_password(password_length))
        wait.until(EC.element_to_be_clickable(L.REGISTER_SUBMIT_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(L.REGISTER_PASSWORD_ERROR)).is_displayed()