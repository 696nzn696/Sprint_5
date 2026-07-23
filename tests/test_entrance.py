from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

#Вход по кнопке «Войти в аккаунт» на главной
def test_login_from_the_main_page(driver, fill_registration_form):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
    driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
    fill_registration_form(driver)
    driver.quit()

#Вход через кнопку «Личный кабинет»
def test_login_via_your_personal_account(driver, fill_registration_form):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/header/nav/a")))
    driver.find_element(By.XPATH, "/html/body/div/div/header/nav/a").click()
    fill_registration_form(driver)
    driver.quit()

#Вход через кнопку в форме регистрации
def test_log_in_via_the_registration_form(driver, fill_registration_form):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
    driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, '/html/body/div/div/main/div/form')))
    driver.find_element(By.XPATH, "/html/body/div/div/main/div/div/p[1]/a").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_login__3hAey')))
    element = driver.find_element(By.XPATH, "/html/body/div/div/main/div/div/p/a")
    driver.execute_script("arguments[0].scrollIntoView();", element)
    driver.find_element(By.XPATH, "/html/body/div/div/main/div/div/p/a").click()
    fill_registration_form(driver)
    driver.quit()

#Вход через кнопку в форме восстановления пароля
def test_log_in_using_the_password_recovery_form(driver, fill_registration_form):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
    driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, '/html/body/div/div/main/div/form')))
    driver.find_element(By.XPATH, "/html/body/div/div/main/div/div/p[2]/a").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_login__3hAey')))
    driver.find_element(By.XPATH, "/html/body/div/div/main/div/div/p/a").click()
    fill_registration_form(driver)
    driver.quit()
