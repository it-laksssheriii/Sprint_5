from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


class TestPersonalAccount:

    def test_click_personal_account_opens_profile_page(self, logged_in_driver):
        wait = WebDriverWait(logged_in_driver, 10)

        wait.until(EC.element_to_be_clickable(L.HEADER_PERSONAL_ACCOUNT_LINK)).click()

        assert wait.until(EC.visibility_of_element_located(L.PROFILE_LINK)).is_displayed()
        assert '/account/profile' in logged_in_driver.current_url
