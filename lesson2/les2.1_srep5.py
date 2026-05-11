from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from time import sleep

def capture(x):
    return str(math.log(abs(12 * math.sin(x))))

robot_radio_locator = (By.ID, 'robotsRule')
print(*robot_radio_locator)


browser = webdriver.Chrome()
try:

    browser.get('https://suninjuly.github.io/math.html')
    x = float((browser.find_element(By.ID, 'input_value')).text)
    cap_input = browser.find_element(By.ID, 'answer')
    sleep(2)
    cap_input.send_keys(capture(x))
    check_box = browser.find_element(By.ID, 'robotCheckbox')
    sleep(2)
    check_box.click()
    # robot_radio = browser.find_element(By.ID, 'robotsRule')
    robot_radio = browser.find_element(*robot_radio_locator)
    sleep(2)
    robot_radio.click()
    submit = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    sleep(2)
    submit.click()
finally:
    sleep(2)
    browser.quit()