from selenium import webdriver
base_url = 'https://www.saucedemo.com/'
base_login = 'standard_user'
base_pass = 'secret_sauce'

"""Определение и настройки ChromeDriver"""
def open_chrome():
    options = webdriver.ChromeOptions()
    options.add_experimental_option('detach', True)
    options.add_argument('--guest')
    options.add_argument('--headless')
    driver = webdriver.Chrome(options = options)
    driver.get(base_url)
    driver.maximize_window()
    return driver
