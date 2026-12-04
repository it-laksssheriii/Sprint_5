import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


class TestAccountToConstructor:

    @pytest.mark.parametrize(
        'locator',
        [L.HEADER_CONSTRUCTOR_LINK, L.HEADER_LOGO]
    )
    def test_click_from_personal_account_opens_constructor(self, logged_in_driver, locator):
        wait = WebDriverWait(logged_in_driver, 10)
        wait.until(EC.element_to_be_clickable(L.HEADER_PERSONAL_ACCOUNT_LINK)).click()
        wait.until(EC.visibility_of_element_located(L.PROFILE_LINK))

        wait.until(EC.element_to_be_clickable(locator)).click()

        assert wait.until(EC.visibility_of_element_located(L.MAIN_PAGE_TITLE)).is_displayed()
