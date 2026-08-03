import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
from locators import *


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def fill_registration_form_enter_button(browser):
    browser.get(URL_BROWSER)
    WebDriverWait(browser, 3).until(expected_conditions.visibility_of_element_located((BUTTON_LOGIN_ACCOUNT)))
    browser.find_element(*BUTTON_LOGIN_ACCOUNT).click()
    WebDriverWait(browser, 10).until(expected_conditions.visibility_of_element_located((EMAIL)))
    browser.find_element(*EMAIL).send_keys('anastasiiazotkina47999@mail.ru') 
    browser.find_element(*PASSWORD).send_keys('йцук1234')
    browser.find_element(*BUTTON_LOGIN).click()
