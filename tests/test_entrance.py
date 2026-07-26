from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestEntrance:

    def test_login_from_the_main_page(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        fill_registration_form(driver)
        driver.quit()

    def test_login_via_your_personal_account(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//a[@href='/account']")))
        driver.find_element(By.XPATH, "//a[@href='/account']").click()
        fill_registration_form(driver)
        driver.quit()

    def test_log_in_via_the_registration_form(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
        driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_login__3hAey')))
        element = driver.find_element(By.CSS_SELECTOR, "a[href='/login']")
        driver.execute_script("arguments[0].scrollIntoView();", element)
        driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
        fill_registration_form(driver)
        driver.quit()

    def test_log_in_using_the_password_recovery_form(driver, fill_registration_form):
        driver = webdriver.Chrome()
        driver.get("https://stellarburgers.education-services.ru/")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")))
        driver.find_element(By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//h2[text()='Вход']")))
        driver.find_element(By.CSS_SELECTOR, "a[href='/forgot-password']").click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_login__3hAey')))
        driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
        fill_registration_form(driver)
        driver.quit()
