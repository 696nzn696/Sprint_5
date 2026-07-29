import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestEntrance:

    def test_login_from_the_main_page(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        order_button = driver.find_element(BUTTON_PLACE_AN_ORDER)
        assert order_button.is_displayed()
        exit_browser(driver)

    def test_login_via_your_personal_account(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        driver.find_element(LINK_ACCOUNT_HEADER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        order_button = driver.find_element(BUTTON_PLACE_AN_ORDER)
        assert order_button.is_displayed()
        exit_browser(driver)

    def test_log_in_via_the_registration_form(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        driver.find_element(LINK_REGISTER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((FROM_REGISTER)))
        element = driver.find_element(LINK_LOGIN_FORM)
        driver.execute_script("arguments[0].scrollIntoView();", element)
        driver.find_element(LINK_LOGIN_FORM).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        order_button = driver.find_element(BUTTON_PLACE_AN_ORDER)
        assert order_button.is_displayed()
        exit_browser(driver)

    def test_log_in_using_the_password_recovery_form(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        driver.find_element(LINK_FORGOT_PASSWORD).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((FROM_REGISTER)))
        driver.find_element(LINK_LOGIN_FORM).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((BUTTON_PLACE_AN_ORDER)))
        order_button = driver.find_element(BUTTON_PLACE_AN_ORDER)
        assert order_button.is_displayed()
        exit_browser(driver)
