from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/")
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_link__1fOlj')))
driver.find_element(By.CLASS_NAME, 'Auth_link__1fOlj').click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, '/html/body/div/div/main/div/form/button')))
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[1]/div/div/input').send_keys('Анастасия')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[2]/div/div/input').send_keys('anastasiiazotkina47999@mail.ru')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[3]/div/div/input').send_keys('йцук1234')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/button').click()
driver.quit()


driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/")
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, 'Auth_link__1fOlj')))
driver.find_element(By.CLASS_NAME, 'Auth_link__1fOlj').click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, '/html/body/div/div/main/div/form/button')))
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[1]/div/div/input').send_keys('Анастасия')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[2]/div/div/input').send_keys('anastasiiazotkina47999@mail.ru')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/fieldset[3]/div/div/input').send_keys('1234')
driver.find_element(By.XPATH, '/html/body/div/div/main/div/form/button').click()
error_message = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, 'p.input__error.text_type_main-default')))
assert error_message.text == "Некорректный пароль"
driver.quit()
