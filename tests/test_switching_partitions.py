import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *

class TestSwitchingPartitions:

    def test_transfer_to_personal_account(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(BUTTON_LOGIN_ACCOUNT).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        driver.find_element(LINK_ACCOUNT_HEADER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((CONTAINER_ACCOUNT)))
        container_account_displayed = driver.find_element(CONTAINER_ACCOUNT)
        assert container_account_displayed.is_displayed()
        exit_browser(driver)

    def test_switching_to_the_constructor(self, driver, open_browser, exit_browser, fill_registration_form):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUN)))
        driver.find_element(BUTTON_LOGIN_ACCOUN).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_LOGIN)))
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_ACCOUNT_HEADER)))
        driver.find_element(LINK_ACCOUNT_HEADER).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((LINK_CONSTRUCTOR)))
        driver.find_element(LINK_CONSTRUCTOR).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((SECTION_BUILD_BURGER)))
        section_build_burger_displayed = driver.find_element(SECTION_BUILD_BURGER)
        assert section_build_burger_displayed.is_displayed()
        exit_browser(driver)
