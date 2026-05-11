from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from time import sleep

def calc(x):
    return str(math.log(abs(12*math.sin(x))))


browser = webdriver.Chrome()
browser.get('http://suninjuly.github.io/redirect_accept.html')
browser.find_element(By.CSS_SELECTOR, "[type='submit']").click()
new_tab = browser.window_handles[1]
browser.switch_to.window(new_tab)
x = int(browser.find_element(By.ID, 'input_value').text)
browser.find_element(By.ID, 'answer').send_keys(calc(x))
browser.find_element(By.TAG_NAME, 'button').click()
sleep(4)