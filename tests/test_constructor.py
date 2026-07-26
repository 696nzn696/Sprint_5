from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestConstructor:

    def test_transitions_between_sections_in_the_constructor(self):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//span[contains(text(), 'Начинки')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Начинки']")))
        driver.find_element(By.XPATH, "//span[contains(text(), 'Соусы')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Соусы']")))
        driver.find_element(By.XPATH, "//span[contains(text(), 'Булки')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Булки']")))
        driver.quit()
