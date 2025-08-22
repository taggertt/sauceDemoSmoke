from datetime import datetime
from selenium.webdriver import Keys, ActionChains
from sel import *
from sauceSelenium import *
import time
import pytest

"""Значения переменных для теста"""
wrong_login = 'abc'
exp_text_message_error = 'Epic sadface: Username and password do not match any user in this service'
after_jump_url = 'https://www.saucedemo.com/inventory.html'
exp_text_item_price_high_sort = '$49.99'
cur_date = datetime.now().strftime('%Y-%m-%d_%H-%M')
name_screenshot = 'screens/screenshot-' + str(cur_date) + '.png'
url_about = 'https://saucelabs.com/'
name_prod_1 = 'Sauce Labs Backpack'
name_prod_2 = 'Sauce Labs Bike Light'
price_prod_1 = '$29.99'
price_prod_2 = '$9.99'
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

"""Функциональные тесты"""
def test_login_valid_user(using_driver): # Прохождение авторизации (позитивное)
    user_type(base_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)


def test_invalid_login_data(using_driver): # Ошибка при авторизации (негативное)
    user_type(wrong_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)
    real_text = define_text_error(using_driver)
    assert real_text.text == exp_text_message_error


def test_jump(using_driver):
    user_type(base_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)
    cur_url = using_driver.current_url
    assert cur_url == after_jump_url


def test_select_filter(using_driver):
    user_type(base_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)
    select_sort_button(using_driver).click()
    select_sort_button(using_driver).send_keys(Keys.PAGE_DOWN)
    select_sort_button(using_driver).send_keys(Keys.RETURN)
    real_text = first_item_price_in_search(using_driver).text
    assert real_text in exp_text_item_price_high_sort


def test_save_screenshot(using_driver):
    user_type(base_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)
    using_driver.save_screenshot(name_screenshot)


def test_scroll_down(using_driver):
    user_type(base_login, using_driver)
    password_type(base_pass, using_driver)
    click_login(using_driver)
    time.sleep(2)
    using_driver.execute_script('window.scrollTo(0, 100)')
    using_driver.save_screenshot(f'screens/scrolltest-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')


def test_actions_with_elements(using_driver):
    auth(base_login, base_pass, using_driver)
    action = ActionChains(using_driver)
    element_t_shirt = using_driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-fleece-jacket"]')
    action.move_to_element(element_t_shirt).perform()
    time.sleep(2)
    element_t_shirt.click()
    using_driver.execute_script('window.scrollTo(0, 0)')
    time.sleep(2)
    card = using_driver.find_element(By.XPATH, '//a[@data-test="shopping-cart-link"]')
    card.click()
    using_driver.save_screenshot(f'screens/movetest-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')


def test_hidden_element(using_driver):
    auth(base_login, base_pass, using_driver)
    burger_menu = using_driver.find_element(By.XPATH, '//button[@id="react-burger-menu-btn"]')
    burger_menu.click()
    time.sleep(1)
    about_button = using_driver.find_element(By.XPATH, '//a[@id="about_sidebar_link"]')
    about_button.click()
    time.sleep(1)
    using_driver.save_screenshot(f'screens/hidden_button_test-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')
    fact_about_url = using_driver.current_url
    assert fact_about_url == url_about

"""Полное тестирование бизнес процесса"""
def test_full_business_process(using_driver):
    count = 0
    count_e = 0
    auth(base_login, base_pass, using_driver) # авторизация пользователя

    url_inventory = using_driver.current_url

    print()
    add_info_file(f'{datetime.now().strftime("%Y-%m-%d_%H-%M")}') # запись в файл даты теста
    count += 1
    add_info_file('Full business process testing')
    count += 1

    try:
        assert url_inventory == after_jump_url # проверка на соответствие адреса страницы после перехода
        add_info_file('Passed go to page INVENTORY')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong redirect after login')
        add_info_file(f'Actual: {url_inventory}')
        add_info_file(f'Expected: {after_jump_url}')
        count += 3
        count_e += 1

    using_driver.save_screenshot(f'screens/endtest_auth-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')

    """Блок сравнения товаров"""
    real_name_prod_1 = text_product_1(using_driver).strip()
    real_name_prod_2 = text_product_2(using_driver).strip()
    real_price_prod_1 = price_product_1(using_driver).strip()
    real_price_prod_2 = price_product_2(using_driver).strip()

    try:
        assert real_name_prod_1 == name_prod_1
        add_info_file('Passed name product 1')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong name product 1')
        add_info_file(f'Actual: {real_name_prod_1}')
        add_info_file(f'Expected: {name_prod_1}')
        count += 3
        count_e += 1
    try:
        assert real_name_prod_2 == name_prod_2
        add_info_file('Passed name product 2')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong name product 2')
        add_info_file(f'Actual: {real_name_prod_2}')
        add_info_file(f'Expected: {name_prod_2}')
        count += 3
        count_e += 1

    try:
        assert real_price_prod_1 == price_prod_1
        add_info_file('Passed price product 1')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong price product 1')
        add_info_file(f'Actual: {real_price_prod_1}')
        add_info_file(f'Expected: {price_prod_1}')
        count += 3
        count_e += 1

    try:
        assert real_price_prod_2 == price_prod_2
        add_info_file('Passed price product 2')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong price product 2')
        add_info_file(f'Actual: {real_price_prod_2}')
        add_info_file(f'Expected: {price_prod_2}')
        count += 3
        count_e += 1

    """Добавление товаров в корзину"""
    add_to_cart_pr_1(using_driver) # 1й товар в корзине
    time.sleep(1)
    add_to_cart_pr_2(using_driver) # 2й товар в корзине
    time.sleep(1)
    using_driver.save_screenshot(f'screens/endtest_added-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')
    open_cart(using_driver) # Переход в корзину

    real_url_cart = using_driver.current_url
    using_driver.save_screenshot(f'screens/endtest_cart-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')

    try:
        assert real_url_cart == url_cart # Проверка url для корзины
        add_info_file('Passed url cart')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong url cart')
        add_info_file(f'Actual: {real_url_cart}')
        add_info_file(f'Expected: {url_cart}')
        count += 3
        count_e += 1

    """Проверка данных товаров в корзине"""
    real_name_item_1_in_cart = first_item_name(using_driver)
    real_price_item_1_in_cart = first_item_price(using_driver)
    real_name_item_2_in_cart = second_item_name(using_driver)
    real_price_item_2_in_cart = second_item_price(using_driver)

    try:
        assert real_name_item_1_in_cart == name_prod_1
        add_info_file('Passed name product 1 in cart')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong name product 1 in cart')
        add_info_file(f'Actual: {real_name_item_1_in_cart}')
        add_info_file(f'Expected: {name_prod_1}')
        count += 3
        count_e += 1

    try:
        assert real_price_item_1_in_cart == price_prod_1
        add_info_file('Passed price product 1 in cart')
        count += 1
    except AssertionError:
        add_info_file('Error: Wrong price product 1 in cart')
        add_info_file(f'Actual: {real_price_item_1_in_cart}')
        add_info_file(f'Expected: {price_prod_1}')
        count += 3
        count_e += 1

    try:
        assert real_name_item_2_in_cart == name_prod_2
        add_info_file('Passed name product 2 in cart')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong name for product 2 in cart')
        add_info_file(f'Actual: {real_name_item_2_in_cart}')
        add_info_file(f'Expected: {name_prod_2}')
        count += 3
        count_e += 1

    try:
        assert real_price_item_2_in_cart == price_prod_2
        add_info_file('Passed price product 2 in cart')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong price for product 2 in cart')
        add_info_file(f'Actual: {real_price_item_2_in_cart}')
        add_info_file(f'Expected: {price_prod_2}')
        count += 3
        count_e += 1


    """Оплата товаров"""
    click_checkout(using_driver)
    real_checkout_url_one = using_driver.current_url
    using_driver.save_screenshot(f'screens/endtest_checkout_step1-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')

    try:
        assert real_checkout_url_one == url_checkout_one # Проверка перехода на страницу оплаты step_1
        add_info_file('Passed url checkout step 1')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong url checkout step 1')
        add_info_file(f'Actual: {real_checkout_url_one}')
        add_info_file(f'Expected: {url_checkout_one}')
        count += 3
        count_e += 1

    input_customer_data(using_driver, name_customer, last_name, code) # Внесение данных о пользователе
    continue_button_cart(using_driver) # Переход на вторую страницу оплаты
    real_checkout_two_url = using_driver.current_url
    using_driver.save_screenshot(f'screens/endtest_checkout_step2-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')

    try:
        assert real_checkout_two_url == url_checkout_two # Проверка перехода на вторую страницу оплаты
        add_info_file('Passed checkout step 1')
        count += 1
    except AssertionError:
        add_info_file('Error: in continue step 1 checkout')
        add_info_file(f'Actual: {real_checkout_two_url}')
        add_info_file(f'Expected: {url_checkout_two}')
        count += 3
        count_e += 1

    try:
        assert real_name_item_1_in_cart == name_prod_1 # Проверка имени первого товара
        add_info_file('Passed name product_1 on step 2')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong name product_1 on step 2')
        add_info_file(f'Actual: {real_name_item_1_in_cart}')
        add_info_file(f'Expected: {name_prod_1}')
        count += 3
        count_e += 1
    try:
        assert real_price_item_1_in_cart == price_prod_1 # Проверка цены первого товара
        add_info_file('Passed price product_1 on step 2')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong price product_1 on step 2')
        add_info_file(f'Actual: {real_price_item_1_in_cart}')
        add_info_file(f'Expected: {price_prod_1}')
        count += 3
        count_e += 1

    try:
        assert real_name_item_2_in_cart == name_prod_2 # Проверка имени второго товара
        add_info_file('Passed name product_2 on step 2')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong price product_2 on step 2')
        add_info_file(f'Actual: {real_name_item_2_in_cart}')
        add_info_file(f'Expected: {name_prod_2}')
        count += 3
        count_e += 1

    try:
        assert real_price_item_2_in_cart == price_prod_2 # Проверка цены второго товара
        add_info_file('Passed price product_2 on step 2')
    except AssertionError:
        add_info_file('Error: wrong price product_2 on step 2')
        add_info_file(f'Actual: {real_price_item_2_in_cart}')
        add_info_file(f'Expected: {price_prod_2}')
        count += 3
        count_e += 1

    real_summary_subtotal = subtotal_value(using_driver)

    try:
        assert real_summary_subtotal == summary_subtotal
        add_info_file('Passed check subtotal item step 2')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong subtotal item step 2')
        add_info_file(f'Actual: {real_summary_subtotal}')
        add_info_file(f'Expected: {summary_subtotal}')
        count += 3
        count_e += 1

    finish_button_click(using_driver)
    real_checkout_complete_url = using_driver.current_url
    using_driver.save_screenshot(f'screens/endtest_finish-{datetime.now().strftime("%Y-%m-%d_%H-%M")}.png')

    try:
        assert real_checkout_complete_url == url_checkout_complete # Проверка перехода на страницу уведомления о завершении покупки
        add_info_file('Passed check url checkout complete')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong checkout complete url')
        add_info_file(f'Actual: {real_checkout_complete_url}')
        add_info_file(f'Expected: {url_checkout_complete}')
        count += 3
        count_e += 1

    real_text_h2 = text_after_checkout_complete(using_driver)

    try:
        assert real_text_h2 == text_h2_checkout_complete # Проверка текста в header2 на странице уведомления о завершении покупки
        add_info_file('Passed text in h2 after checkout complete')
        count += 1
    except AssertionError:
        add_info_file('Error: wrong text in h2 after checkout complete')
        add_info_file(f'Actual: {real_text_h2}')
        add_info_file(f'Expected: {text_h2_checkout_complete}')
        count += 3
        count_e += 1

    add_info_file('**********************')
    count += 1
    if count_e == 0:
        add_info_file('Finished smoke test')
        count += 1
        add_info_file('')
        count += 1
    else:
        add_info_file(f'Test failed with {count_e} error')
        count += 1
        add_info_file('')
        count += 1

    read_info_file(count) # Вывод на экран записей о последнем тесте
