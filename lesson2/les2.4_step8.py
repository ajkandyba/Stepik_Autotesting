from selenium import webdriver
from selenium.webdriver.common.by import By
import math
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

def calc(x):
    return str(math.log(abs(12*math.sin(x))))


browser = webdriver.Chrome()
browser.get('http://suninjuly.github.io/explicit_wait2.html')
wait = WebDriverWait(browser, 15)
wait.until(EC.text_to_be_present_in_element((By.ID, 'price'),'$100'))
browser.find_element(By.ID, 'book').click()
x = int(browser.find_element(By.ID, 'input_value').text)
browser.find_element(By.ID, 'answer').send_keys(calc(x))
browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
sleep(4)


# new_tab = browser.window_handles[1]
# browser.switch_to.window(new_tab)
# x = int(browser.find_element(By.ID, 'input_value').text)
# browser.find_element(By.ID, 'answer').send_keys(calc(x))
# browser.find_element(By.TAG_NAME, 'button').click()
# sleep(4)