from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from time import sleep

def capture(x):
    return str(math.log(abs(12 * math.sin(x))))

browser = webdriver.Chrome()
try:

    browser.get('https://suninjuly.github.io/get_attribute.html')
    treasure = browser.find_element(By.ID, 'treasure')
    x = int(treasure.get_attribute('valuex'))
    cap_input = browser.find_element(By.ID, 'answer')
    sleep(2)
    cap_input.send_keys(capture(x))
    check_box = browser.find_element(By.ID, 'robotCheckbox')
    sleep(2)
    check_box.click()
    robot_radio = browser.find_element(By.ID, 'robotsRule')
    sleep(2)
    robot_radio.click()
    submit = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    sleep(2)
    submit.click()
finally:
    sleep(2)
    browser.quit()