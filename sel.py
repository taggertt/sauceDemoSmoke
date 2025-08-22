from selenium.webdriver.common.by import By

base_login = 'standard_user'
base_pass = 'secret_sauce'

"""Селекторы, авторизация, клики по кнопкам"""
def user_type(login, dr):
    username = dr.find_element(By.XPATH, '//input[@id="user-name"]')  # xpath name
    username.click()
    username.clear()
    username.send_keys(login)

def password_type(text_pass, dr):
    password = dr.find_element(By.XPATH, '//input[@id="password"]') #xpath pass
    password.click()
    password.clear()
    password.send_keys(text_pass)


def define_text_error(dr):
    text_error = dr.find_element(By.XPATH, '//h3[@data-test="error"]')
    return text_error


def click_login(dr):
    login_button = dr.find_element(By.XPATH, '//input[@id="login-button"]')
    login_button.click()


def select_sort_button(dr):
    sort_button = dr.find_element(By.XPATH, '//select[@class="product_sort_container"]')
    return sort_button


def first_item_price_in_search(dr):
    price_field = dr.find_element(By.XPATH, '//*[@id="inventory_container"]/div/div[1]/div[2]/div[2]/div')
    return price_field


def auth(login, ps, dr):
    user_type(login, dr)
    password_type(ps, dr)
    click_login(dr)



def text_product_1(dr):
    product_1 = dr.find_element(By.XPATH, '//a[@id="item_4_title_link"]')
    name_product_1 = product_1.text
    return name_product_1


def text_product_2(dr):
    product_2 = dr.find_element(By.XPATH, '//a[@id="item_0_title_link"]')
    name_product_2 = product_2.text
    return name_product_2



def price_product_1(dr):
    price_1 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_price"])[1]')
    value_price_1 = price_1.text
    return value_price_1


def price_product_2(dr):
    price_2 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_price"])[2]')
    value_price_2 = price_2.text
    return value_price_2


def add_to_cart_pr_1(dr):
    add_pr_1_button = dr.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-backpack"]')
    add_pr_1_button.click()


def add_to_cart_pr_2(dr):
    add_pr_2_button = dr.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-bike-light"]')
    add_pr_2_button.click()


def open_cart(dr):
    cart_button = dr.find_element(By.XPATH, '//a[@class="shopping_cart_link"]')
    cart_button.click()


def first_item_name(dr):
    name_item_1 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_name"])[1]')
    return name_item_1.text


def first_item_price(dr):
    price_item_1 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_price"])[1]')
    return price_item_1.text


def second_item_name(dr):
    name_item_2 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_name"])[2]')
    return name_item_2.text


def second_item_price(dr):
    price_item_2 = dr.find_element(By.XPATH, '(//div[@class="inventory_item_price"])[2]')
    return price_item_2.text


def click_checkout(dr):
    checkout_button = dr.find_element(By.XPATH, '//button[@id="checkout"]')
    checkout_button.click()


def input_customer_data(dr, name, last_name, zip_code):
    first_name_input = dr.find_element(By.XPATH, '//input[@id="first-name"]')
    first_name_input.clear()
    first_name_input.send_keys(name)
    last_name_input = dr.find_element(By.XPATH, '//input[@id="last-name"]')
    last_name_input.clear()
    last_name_input.send_keys(last_name)
    zip_code_input = dr.find_element(By.XPATH, '//input[@id="postal-code"]')
    zip_code_input.clear()
    zip_code_input.send_keys(zip_code)


def continue_button_cart(dr):
    continue_button = dr.find_element(By.XPATH, '//input[@id="continue"]')
    continue_button.click()


def subtotal_value(dr):
    subtotal = dr.find_element(By.XPATH, '//div[@class="summary_subtotal_label"]')
    return subtotal.text


def finish_button_click(dr):
    finish_button = dr.find_element(By.XPATH, '//button[@id="finish"]')
    finish_button.click()


def text_after_checkout_complete(dr):
    checkout_complete_h2 = dr.find_element(By.XPATH, '//h2[@class="complete-header"]')
    text_h2 = checkout_complete_h2.text
    return text_h2


"""Запись и чтение из файла"""
def add_info_file(text):
    with open('result/file.txt', 'a') as add_info:
        add_info.write(text + '\n')


def read_info_file(count):
    with open('result/file.txt', 'r') as read_info:
        export = read_info.readlines()
        for i in range(len(export) - count, len(export)):
            print(export[i].strip())