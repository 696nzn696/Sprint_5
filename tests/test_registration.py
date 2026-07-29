import pytest
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *

class TestRegistration:

    def test_successful_registration(self, driver, open_browser, exit_browser):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BLINK_REGISTER)))
        driver.find_element(LINK_REGISTER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_REGISTER)))
        driver.find_element(INPUT_NAME_REGISTER).send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        driver.find_element(INPUT_EMAIL_REGISTER).send_keys(random_email)
        random_password = random.randint(00000, 999999)
        driver.find_element(INPUT_PASSWORD_REGISTER).send_keys(random_password)
        driver.find_element(BUTTON_REGISTER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        driver.find_element(EMAIL).send_keys(random_email)
        driver.find_element(PASSWORD).send_keys(random_password)
        driver.find_element(BUTTON_LOGIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        button_place_order_displayed = driver.find_element(BUTTON_PLACE_AN_ORDER)
        assert button_place_order_displayed.is_displayed()
        exit_browser(driver)

    def test_registration_with_invalid_password(self, driver, open_browser, exit_browser):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_REGISTER)))
        driver.find_element(LINK_REGISTER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_REGISTER)))
        driver.find_element(INPUT_NAME_REGISTER).send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        driver.find_element(INPUT_EMAIL_REGISTER).send_keys(random_email)
        random_password = random.randint(0000, 9999)
        driver.find_element(INPUT_PASSWORD_REGISTER).send_keys(random_password)
        driver.find_element(BUTTON_REGISTER).click()
        error_message = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((ERROR_INVALID_PASSWORD)))
        assert error_message.text == "Некорректный пароль"
        exit_browser(driver)
