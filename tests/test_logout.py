from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


class TestLogout:

    def test_logout_button_opens_login_page(self, logged_in_driver):
        wait = WebDriverWait(logged_in_driver, 10)

        wait.until(EC.element_to_be_clickable(L.HEADER_PERSONAL_ACCOUNT_LINK)).click()

        wait.until(EC.element_to_be_clickable(L.PROFILE_LOGOUT_BUTTON)).click()

        assert wait.until(EC.visibility_of_element_located(L.LOGIN_PAGE_TITLE)).is_displayed()