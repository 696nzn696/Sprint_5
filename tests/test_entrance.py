from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestEntrance:

    def test_login_from_the_main_page(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((EMAIL)))
        browser.find_element(*EMAIL).send_keys('anastasiiazotkina47999@mail.ru')
        browser.find_element(*PASSWORD).send_keys('йцук1234')
        browser.find_element(*BUTTON_LOGIN).click()
        assert WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))

    def test_login_via_your_personal_account(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        browser.find_element(*LINK_ACCOUNT_HEADER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*EMAIL).send_keys('anastasiiazotkina47999@mail.ru')
        browser.find_element(*PASSWORD).send_keys('йцук1234')
        browser.find_element(*BUTTON_LOGIN).click()
        assert WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))

    def test_log_in_via_the_registration_form(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*LINK_REGISTER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((FROM_REGISTER)))
        element = browser.find_element(*LINK_LOGIN_FORM)
        browser.execute_script("arguments[0].scrollIntoView();", element)
        browser.find_element(*LINK_LOGIN_FORM).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*EMAIL).send_keys('anastasiiazotkina47999@mail.ru') 
        browser.find_element(*PASSWORD).send_keys('йцук1234')
        browser.find_element(*BUTTON_LOGIN).click()
        assert WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))

    def test_log_in_using_the_password_recovery_form(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*LINK_FORGOT_PASSWORD).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((FROM_REGISTER)))
        browser.find_element(*LINK_LOGIN_FORM).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*EMAIL).send_keys('anastasiiazotkina47999@mail.ru')
        browser.find_element(*PASSWORD).send_keys('йцук1234')
        browser.find_element(*BUTTON_LOGIN).click()
        assert WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
