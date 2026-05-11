from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from time import sleep

def calc(x):
    return str(math.log(abs(12*math.sin(x))))


driver = webdriver.Chrome()
driver.get('http://suninjuly.github.io/alert_accept.html')
driver.find_element(By.TAG_NAME, 'button').click()
confirm = driver.switch_to.alert
confirm.accept()
x = int(driver.find_element(By.ID, 'input_value').text)
driver.find_element(By.ID, 'answer').send_keys(calc(x))
driver.find_element(By.TAG_NAME, 'button').click()
sleep(4)
