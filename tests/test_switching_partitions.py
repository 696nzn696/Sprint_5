from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestSwitchingPartitions:

    def test_transfer_to_personal_account(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[contains(@href, 'account')]")))
        driver.find_element(By.XPATH, "//a[contains(@href, 'account')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "Account_container__ExvtM")))
        driver.quit()

    def test_switching_to_the_constructor(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[contains(@href, 'account')]")))
        driver.find_element(By.XPATH, "//a[contains(@href, 'account')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[contains(@href, 'constructor') or .//p[text()='Конструктор']]")))
        driver.find_element(By.XPATH, "//a[contains(@href, 'constructor') or .//p[text()='Конструктор']]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']")))
        driver.quit()
