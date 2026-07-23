import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def fill_registration_form(driver):
    driver = webdriver.Chrome()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, '/html/body/div/div/main/div/form')))
    driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[1]/div/div/input').send_keys('anastasiiazotkina47999@mail.ru')
    driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[2]/div/div/input').send_keys('йцук1234')
    driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/button').click()
