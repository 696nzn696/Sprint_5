import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


class TestExit:

    def test_log_out_of_account(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BBUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT)))
        driver.find_element(LINK_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((FORM_PROFILE)))
        driver.find_element(BUTTON_LOGOUT).click()
        WebDriverWait(driver, 3).until(expected_conditions.url_to_be((URL_LOGIN)))
        current_url = driver.current_url
        assert current_url == URL_LOGIN
        exit_browser(driver)
