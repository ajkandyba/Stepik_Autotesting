from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from time import sleep

browser = webdriver.Chrome()
browser.get('https://suninjuly.github.io/selects1.html')
num1 = int(browser.find_element(By.ID, 'num1').text)
num2 = int(browser.find_element(By.ID, 'num2').text)
sum = str(num1 + num2)
select = Select(browser.find_element(By.TAG_NAME, 'select'))
select.select_by_value(sum)
browser.find_element(By.CSS_SELECTOR, '[type = "submit"]').click()
sleep(5)
browser.quit()