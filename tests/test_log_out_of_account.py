from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestExit:

    def test_log_out_of_account(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        fill_registration_form(driver)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[@href='/account']")))
        driver.find_element(By.XPATH, "//a[@href='/account']").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "Profile_profileList__3vTor")))
        driver.find_element(By.XPATH, "//button[text()='Выход']").click()
        WebDriverWait(driver, 3).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/login"))
        driver.quit()
