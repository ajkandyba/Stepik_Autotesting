# import os
#
# current_dir = os.path.abspath(os.path.dirname(__file__))    # получаем путь к директории текущего исполняемого файла
# file_path = os.path.join(current_dir, 'file.txt')           # добавляем к этому пути имя файла
# element.send_keys(file_path)
# print(current_dir)

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

browser = webdriver.Chrome()
browser.get('http://suninjuly.github.io/file_input.html')
browser.find_element(By.NAME, 'firstname').send_keys('Alex')
browser.find_element(By.NAME, 'lastname').send_keys('Kandyba')
browser.find_element(By.NAME, 'email').send_keys('kan@mail.com')
browser.find_element(By.ID, 'file').send_keys(r'C:\Work\AutoTesting2\test.txt')
sleep(1)
browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
sleep(5)
browser.quit()
