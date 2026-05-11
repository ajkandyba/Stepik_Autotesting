from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from time import sleep

def calc(x):
    return str(math.log(abs(12 * math.sin(x))))

browser = webdriver.Chrome()
browser.get('https://suninjuly.github.io/execute_script.html')
x = int(browser.find_element(By.ID, 'input_value').text)

browser.find_element(By.ID, 'answer').send_keys(calc(x))

submit = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
browser.execute_script("return arguments[0].scrollIntoView(true);", submit)

browser.find_element(By.ID, 'robotCheckbox').click()
browser.find_element(By.ID, 'robotsRule').click()

submit.click()
sleep(3)
browser.quit()