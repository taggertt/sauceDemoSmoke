from datetime import datetime
from itertools import count

from selenium.webdriver import Keys, ActionChains
from sel import *
from sauceSelenium import *
import time
import pytest

"""Значения переменных для теста"""
url_main = 'https://www.saucedemo.com/inventory.html'
name_customer = 'Vlad'
last_name = 'Topalov'
code = '020000'
url_checkout_two = 'https://www.saucedemo.com/checkout-step-two.html'
url_cart = 'https://www.saucedemo.com/cart.html'
url_checkout_one = 'https://www.saucedemo.com/checkout-step-one.html'
summary_subtotal = 'Item total: $39.98'
url_checkout_complete = 'https://www.saucedemo.com/checkout-complete.html'
text_h2_checkout_complete = 'Thank you for your order!'

@pytest.fixture

def using_driver(): # драйвер для всех тестов
    driver = open_chrome()
    yield driver # после завершения всех шагов определённого теста выполнять driver.quit()
    driver.quit()


"""Полное тестирование бизнес процесса"""
def test_full_business_process(using_driver):
    auth(base_login, base_pass, using_driver) # авторизация пользователя
    name_prod_1 = first_item_name_in_search(using_driver)
    name_prod_2 = second_item_name_in_search(using_driver)
    price_prod_1 = first_item_price_in_search(using_driver)
    price_prod_2 = second_item_price_in_search(using_driver)
    url_inventory = using_driver.current_url
    print()

    assert url_inventory == url_main # проверка на соответствие адреса страницы после перехода
    print('Passed go to page INVENTORY')

    """Добавление товаров в корзину"""
    add_to_cart_pr_1(using_driver) # 1й товар в корзине
    time.sleep(1)
    add_to_cart_pr_2(using_driver) # 2й товар в корзине
    time.sleep(1)
    open_cart(using_driver) # Переход в корзину
    real_url_cart = using_driver.current_url

    assert real_url_cart == url_cart # Проверка url для корзины
    print('Passed url cart')

    """Проверка данных товаров в корзине"""
    real_name_item_1_in_cart = first_item_name(using_driver)
    real_price_item_1_in_cart = first_item_price(using_driver)
    real_name_item_2_in_cart = second_item_name(using_driver)
    real_price_item_2_in_cart = second_item_price(using_driver)

    assert real_name_item_1_in_cart == name_prod_1
    print('Passed name product 1 in cart')

    assert real_price_item_1_in_cart == price_prod_1
    print('Passed price product 1 in cart')

    assert real_name_item_2_in_cart == name_prod_2
    print('Passed name product 2 in cart')

    assert real_price_item_2_in_cart == price_prod_2
    print('Passed price product 2 in cart')

    """Оплата товаров"""
    click_checkout(using_driver)
    real_checkout_url_one = using_driver.current_url

    assert real_checkout_url_one == url_checkout_one # Проверка перехода на страницу оплаты step_1
    print('Passed url checkout step 1')

    input_customer_data(using_driver, name_customer, last_name, code) # Внесение данных о пользователе
    continue_button_cart(using_driver) # Переход на вторую страницу оплаты
    real_checkout_two_url = using_driver.current_url

    assert real_checkout_two_url == url_checkout_two # Проверка перехода на вторую страницу оплаты
    print('Passed checkout step 1')

    assert real_name_item_1_in_cart == name_prod_1 # Проверка имени первого товара
    print('Passed name product_1 on step 2')

    assert real_price_item_1_in_cart == price_prod_1 # Проверка цены первого товара
    print('Passed price product_1 on step 2')

    assert real_name_item_2_in_cart == name_prod_2 # Проверка имени второго товара
    print('Passed name product_2 on step 2')


    assert real_price_item_2_in_cart == price_prod_2 # Проверка цены второго товара
    print('Passed price product_2 on step 2')

    real_summary_subtotal = subtotal_value(using_driver)

    assert real_summary_subtotal == summary_subtotal
    print('Passed check subtotal item step 2')

    finish_button_click(using_driver)
    real_checkout_complete_url = using_driver.current_url

    assert real_checkout_complete_url == url_checkout_complete # Проверка перехода на страницу уведомления о завершении покупки
    print('Passed check url checkout complete')

    real_text_h2 = text_after_checkout_complete(using_driver)

    assert real_text_h2 == text_h2_checkout_complete # Проверка текста в header2 на странице уведомления о завершении покупки
    print('Passed text in h2 after checkout complete')

    print('**********************')
    print('Finished smoke test')