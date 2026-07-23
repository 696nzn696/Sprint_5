from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/")
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[2]/div/button")))
driver.find_element(By.XPATH, "/html/body/div/div/main/section[1]/div[1]/div[2]").click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[1]/div[2]/ul[2]/a[4]/p")))
driver.find_element(By.XPATH, "/html/body/div/div/main/section[1]/div[1]/div[3]").click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[1]/div[2]/ul[3]/a[3]/img")))
driver.find_element(By.XPATH, "/html/body/div/div/main/section[1]/div[1]/div[1]").click()
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "/html/body/div/div/main/section[1]/div[2]/ul[1]/a[1]/img")))
driver.quit()
