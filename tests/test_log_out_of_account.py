from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestExit:

    def test_log_out_of_account(self, browser, fill_registration_form_enter_button):
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT)))
        browser.find_element(*LINK_ACCOUNT).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((FORM_PROFILE)))
        browser.find_element(*BUTTON_LOGOUT).click()
        WebDriverWait(browser, 3).until(expected_conditions.url_to_be((URL_LOGIN)))
        current_url = browser.current_url
        assert current_url == URL_LOGIN
