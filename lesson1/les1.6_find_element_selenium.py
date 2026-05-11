# 1. find_element(By.ID, value) — поиск по уникальному атрибуту id элемента. Наиболее стабильный;
# 2. find_element(By.CSS_SELECTOR, value) — поиск элемента с помощью правил на основе CSS. Если отсутствует id, то скорее всего используется CSS_SELECTOR;
# find_element(By.XPATH, value) — поиск с помощью языка запросов XPath
# find_element(By.NAME, value) — поиск по атрибуту name элемента;
# find_element(By.TAG_NAME, value) — поиск элемента по названию тега элемента;
# find_element(By.CLASS_NAME, value) — поиск по значению атрибута class;
# find_element(By.LINK_TEXT, value) — поиск ссылки на странице по полному совпадению;
# find_element(By.PARTIAL_LINK_TEXT, value) — поиск ссылки на странице, если текст селектора совпадает с любой частью текста ссылки.


# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
#
# link = "http://suninjuly.github.io/simple_form_find_task.html"
# browser = webdriver.Chrome()
# browser.get(link)
# button = browser.find_element(By.ID, "submit_button")
# button.click()
#
# # закрываем браузер после всех манипуляций
# browser.quit()


# browser.quit() закрывает все окна, вкладки, и процессы вебдрайвера
# browser.close() закрывает текущее окно браузера




# Для того чтобы гарантировать закрытие, даже если произошла ошибка в предыдущих строках,
# проще всего использовать конструкцию try/finally:

# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# link = "http://suninjuly.github.io/simple_form_find_task.html"
#
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#     button = browser.find_element(By.ID, "submit_button")
#     button.click()
#
# finally:
#     # закрываем браузер после всех манипуляций
#     browser.quit()





