from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestConstructor:

    def test_transition_to_fillings(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*SECTION_FILLINGS).click()
        assert "tab_tab_type_current" in browser.find_element(*SECTION_FILLINGS).get_attribute("class")

    def test_transition_to_sauces(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*SECTION_SAUCES).click()
        assert "tab_tab_type_current" in browser.find_element(*SECTION_SAUCES).get_attribute("class")

    def test_transition_to_buns(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*SECTION_FILLINGS).click()
        browser.find_element(*SECTION_BUNS).click()
        WebDriverWait(browser, 5).until(expected_conditions.presence_of_element_located((By.XPATH, "//span[contains(text(), 'Булки')]/parent::div[contains(@class, 'tab_tab_type_current')]")))
        assert "tab_tab_type_current" in browser.find_element(*SECTION_BUNS).get_attribute("class")
