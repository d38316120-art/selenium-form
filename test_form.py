from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("file:///C:/Users/malid/selenium-form/form.html")

wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.ID, "name")))

driver.find_element(By.ID, "name").send_keys("Vidit Sharma")
driver.find_element(By.ID, "email").send_keys("vidit@example.com")
driver.find_element(By.ID, "password").send_keys("Pass@123")
driver.find_element(By.ID, "submit").click()
print("Form Submitted!")
time.sleep(2)
driver.quit()