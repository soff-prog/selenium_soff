from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Username']"))
)

username_input = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
username_input.send_keys("standard_user")

password_input = driver.find_element(By.XPATH, "//input[contains(@name, 'password')]")
password_input.send_keys("secret_sauce")

boton_login = driver.find_element(By.XPATH, "//input[@id='login-button']")
boton_login.click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'T-Shirt')]"))
)

boton_agregar1 = driver.find_element(By.XPATH, "//div[contains(text(), 'T-Shirt')]/../../..//button")
boton_agregar1.click()

boton_agregar2 = driver.find_element(By.XPATH, "//div[contains(text(), 'Backpack')]/../../..//button")
boton_agregar2.click()

boton_agregar3 = driver.find_element(By.XPATH, "//div[contains(text(), 'Bike Light')]/../../..//button")
boton_agregar3.click()

boton_agregar4 = driver.find_element(By.XPATH, "//div[contains(text(), 'Onesie')]/../../..//button")
boton_agregar4.click()

carrito = driver.find_element(By.XPATH, "//a[@class='shopping_cart_link']")
carrito.click()

time.sleep(10)
