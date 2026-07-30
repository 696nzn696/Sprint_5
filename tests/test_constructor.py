import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locaters import *


class TestConstructor:

    def test_transition_to_fillings(self, driver, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_FILLINGS).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((CLASS_ACTIVE_SECTION_CONSTRUCTOR)))
        fillings_section = driver.find_element(SECTION_FILLINGS)
        active_section = driver.find_element(CLASS_ACTIVE_SECTION_CONSTRUCTOR)
        assert fillings_section in active_section

    def test_transition_to_sauces(self, driver, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_SAUCES).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((CLASS_ACTIVE_SECTION_CONSTRUCTOR)))
        sauces_section = driver.find_element(SECTION_SAUCES)
        active_section = driver.find_element(CLASS_ACTIVE_SECTION_CONSTRUCTOR)
        assert sauces_section in active_section

    def test_transition_to_buns(self, driver, browser):
        browser.get(URL_BROWSER)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_BUNS).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((CLASS_ACTIVE_SECTION_CONSTRUCTOR)))
        buns_section = driver.find_element(SECTION_BUNS)
        active_section = driver.find_element(CLASS_ACTIVE_SECTION_CONSTRUCTOR)
        assert buns_section in active_section
