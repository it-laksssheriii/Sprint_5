from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as L


class TestConstructor:

    def open_constructor(self, driver):
        driver.get(L.BASE_URL)
        return WebDriverWait(driver, 10)

    def test_click_sauces_tab_selects_sauces_section(self, driver):
        wait = self.open_constructor(driver)

        wait.until(EC.element_to_be_clickable(L.CONSTRUCTOR_TAB_SAUCES)).click()

        assert wait.until(EC.visibility_of_element_located(L.CONSTRUCTOR_TAB_SAUCES_ACTIVE)).is_displayed()

    def test_click_fillings_tab_selects_fillings_section(self, driver):
        wait = self.open_constructor(driver)

        wait.until(EC.element_to_be_clickable(L.CONSTRUCTOR_TAB_FILLINGS)).click()

        assert wait.until(EC.visibility_of_element_located(L.CONSTRUCTOR_TAB_FILLINGS_ACTIVE)).is_displayed()

    def test_click_buns_tab_after_sauces_selects_buns_section(self, driver):
        wait = self.open_constructor(driver)

        wait.until(EC.element_to_be_clickable(L.CONSTRUCTOR_TAB_SAUCES)).click()
        wait.until(EC.element_to_be_clickable(L.CONSTRUCTOR_TAB_BUNS)).click()

        assert wait.until(EC.visibility_of_element_located(L.CONSTRUCTOR_TAB_BUNS_ACTIVE)).is_displayed()