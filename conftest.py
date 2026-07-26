import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def fill_registration_form(driver):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
    driver.find_element(By.NAME, "name").send_keys('anastasiiazotkina47999@mail.ru')
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('йцук1234')
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()
    driver.quit()
