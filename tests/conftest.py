import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def fill_registration_form(driver):
    driver.find_element(EMAIL).send_keys('anastasiiazotkina47999@mail.ru')
    driver.find_element(PASSWORD).send_keys('йцук1234')
    driver.find_element(BUTTON_LOGIN).click()
