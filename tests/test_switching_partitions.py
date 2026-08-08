from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestSwitchingPartitions:

    def test_transfer_to_personal_account(self, browser, fill_registration_form_enter_button):
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        browser.find_element(*LINK_ACCOUNT_HEADER).click()
        assert WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((CONTAINER_ACCOUNT)))

    def test_switching_to_the_constructor(self, browser, fill_registration_form_enter_button):
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        browser.find_element(*LINK_ACCOUNT_HEADER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_CONSTRUCTOR)))
        browser.find_element(*LINK_CONSTRUCTOR).click()
        assert WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((SECTION_BUILD_BURGER)))

