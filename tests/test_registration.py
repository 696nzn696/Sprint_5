import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestRegistration:

    def test_successful_registration(self, driver):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/register']")))
        driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[text()='Зарегистрироваться']")))
        driver.find_element(By.NAME, "name").send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        driver.find_element(By.XPATH, '//fieldset[2]/div/div/input').send_keys(random_email)
        random_password = random.randint(00000, 999999)
        driver.find_element(By.XPATH, '//fieldset[3]/div/div/input').send_keys(random_password)
        driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']").click()
        driver.quit()

    def test_registration_with_invalid_password(self, driver):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/register']")))
        driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[text()='Зарегистрироваться']")))
        driver.find_element(By.NAME, "name").send_keys('Анастасия')
        random_email = f"dlmi{random.randint(000, 999)}@mail.ru"
        driver.find_element(By.XPATH, '//fieldset[2]/div/div/input').send_keys(random_email)
        random_password = random.randint(0000, 9999)
        driver.find_element(By.XPATH, '//fieldset[3]/div/div/input').send_keys(random_password)
        driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']").click()
        error_message = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, 'p.input__error.text_type_main-default')))
        assert error_message.text == "Некорректный пароль"
        driver.quit()
