import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locaters import *


class TestConstructor:

    def test_transition_to_fillings(self, driver, open_browser, exit_browser):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_FILLINGS).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_FILLINGS)))
        fillings_text_element = driver.find_element(TEXT_FILLINGS)
        actual_text = fillings_text_element.text.strip()
        assert "Начинки" in actual_text
        exit_browser(driver)

    def test_transition_to_sauces(self, driver, open_browser, exit_browser):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_SAUCES).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_SAUCES)))
        sauces_text_element = driver.find_element(TEXT_SAUCES)
        actual_text = sauces_text_element.text.strip()
        assert "Соусы" in actual_text
        exit_browser(driver)

    def test_transition_to_buns(self, driver, open_browser, exit_browser):
        driver = webdriver.Chrome()
        open_browser(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
        driver.find_element(SECTION_BUNS).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((TEXT_BUNS)))
        buns_text_element = driver.find_element(TEXT_BUNS)
        actual_text = buns_text_element.text.strip()
        assert "Булки" in actual_text
        exit_browser(driver)
