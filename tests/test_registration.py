import random
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *

class TestRegistration:

    def test_successful_registration(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_REGISTER)))
        browser.find_element(*LINK_REGISTER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_REGISTER)))
        browser.find_element(*INPUT_NAME_REGISTER).send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        browser.find_element(*INPUT_EMAIL_REGISTER).send_keys(random_email)
        random_password = random.randint(00000, 999999)
        browser.find_element(*INPUT_PASSWORD_REGISTER).send_keys(random_password)
        browser.find_element(*BUTTON_REGISTER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        browser.find_element(*EMAIL).send_keys(random_email)
        browser.find_element(*PASSWORD).send_keys(random_password)
        browser.find_element(*BUTTON_LOGIN).click()
        button_place_order_displayed = WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        assert button_place_order_displayed.is_displayed()

    def test_registration_with_invalid_password(self, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((LINK_REGISTER)))
        browser.find_element(*LINK_REGISTER).click()
        WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_REGISTER)))
        browser.find_element(*INPUT_NAME_REGISTER).send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        browser.find_element(*INPUT_EMAIL_REGISTER).send_keys(random_email)
        random_password = random.randint(0000, 9999)
        browser.find_element(*INPUT_PASSWORD_REGISTER).send_keys(random_password)
        browser.find_element(*BUTTON_REGISTER).click()
        error_message = WebDriverWait(browser, 5).until(expected_conditions.visibility_of_element_located((ERROR_INVALID_PASSWORD)))
        assert error_message.text == "Некорректный пароль"
