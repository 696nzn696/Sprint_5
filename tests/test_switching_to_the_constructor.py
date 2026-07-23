from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_switching_to_the_constructor(driver, fill_registration_form):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
    driver.find_element(By.XPATH, "/html/body/div/div/main/section[2]/div/button").click()
    fill_registration_form(driver)
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/header/nav/a")))
    driver.find_element(By.XPATH, "/html/body/div/div/header/nav/a").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/div/div")))
    driver.find_element(By.XPATH, "/html/body/div/div/header/nav/ul/li[1]/a").click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[1]")))
    driver.quit()
