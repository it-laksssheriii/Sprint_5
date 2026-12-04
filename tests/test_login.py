import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


class TestLogin:

    @pytest.mark.parametrize(
        'start_url, login_link',
        [
            (L.BASE_URL, L.MAIN_LOGIN_BUTTON),
            (L.BASE_URL, L.HEADER_PERSONAL_ACCOUNT_LINK),
            (L.REGISTER_URL, L.REGISTER_LOGIN_LINK),
            (L.FORGOT_PASSWORD_URL, L.FORGOT_LOGIN_LINK),
        ]
    )
    def test_login_opens_main_page_for_logged_in_user(self, driver, registered_user, start_url, login_link):
        wait = WebDriverWait(driver, 10)

        driver.get(start_url)
        wait.until(EC.element_to_be_clickable(login_link)).click()

        wait.until(EC.visibility_of_element_located(L.LOGIN_EMAIL_INPUT)).send_keys(registered_user['email'])
        wait.until(EC.visibility_of_element_located(L.LOGIN_PASSWORD_INPUT)).send_keys(registered_user['password'])
        wait.until(EC.element_to_be_clickable(L.LOGIN_SUBMIT_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(L.MAIN_ORDER_BUTTON)).is_displayed()