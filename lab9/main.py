from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# кнопки и поля
btn_order_header = (By.XPATH, '//div[@class = "Header_Nav__AGCXC"]/button[text() = "Заказать"]')
input_name = (By.XPATH, "//input[@placeholder='* Имя']")
input_lastname = (By.XPATH, "//input[@placeholder='* Фамилия']")
input_address = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
input_metro = (By.XPATH, "//input[@placeholder='* Станция метро']")
metro_item = (By.XPATH, ".//li[@class='select-search__row']")
input_phone = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
btn_next = (By.XPATH, "//button[text()='Далее']")

input_date = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
rent_dropdown = (By.XPATH, ".//div[text()='* Срок аренды']")
rent_option = (By.XPATH, ".//div[@class = 'Dropdown-menu']/div[text() ='трое суток']")
label_grey = (By.XPATH, "//label[@for='grey']")
input_comment = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
btn_make_order = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']")
btn_confirm_yes = (By.XPATH, "//button[normalize-space()='Да']")
success_msg = (By.XPATH, "//div[contains(., 'Заказ оформлен')]")

# запускаем браузер
driver = webdriver.Chrome()

try:
    driver.get("https://qa-scooter.praktikum-services.ru/")
    print("Сайт открыт")

    # жмем заказать в шапке
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(btn_order_header)
    ).click()

    # заполняем первую форму
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(input_name)
    ).send_keys("Иван")

    driver.find_element(*input_lastname).send_keys("Петров")
    driver.find_element(*input_address).send_keys("ул. Ленина, д. 1")

    # выбираем метро
    driver.find_element(*input_metro).click()
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(metro_item)
    ).click()

    driver.find_element(*input_phone).send_keys("+79991234567")

    driver.find_element(*btn_next).click()
    print("Первая форма заполнена")

    # вторая форма - аренда
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(input_date)
    ).click()

    # Ждём появления самого календаря
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "react-datepicker"))
    )

    # Выбираем первый доступный день
    first_available_day = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class, 'react-datepicker__day') and not(contains(@class, 'react-datepicker__day--disabled'))]")
        )
    )
    first_available_day.click()
    print("Дата выбрана")

    # закрываем календарь
    try:
        WebDriverWait(driver, 3).until(
            EC.invisibility_of_element_located((By.CLASS_NAME, "react-datepicker"))
        )
    except:
        driver.find_element(*input_date).send_keys(Keys.ESCAPE)
        try:
            WebDriverWait(driver, 2).until(
                EC.invisibility_of_element_located((By.CLASS_NAME, "react-datepicker"))
            )
        except:
            driver.execute_script("document.querySelector('.react-datepicker').remove();")
    print("Календарь закрыт")

    # срок аренды
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(rent_dropdown)
    ).click()

    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(rent_option)
    ).click()
    print("Срок аренды выбран")

    # чекбокс кликаем по label
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(label_grey)
    ).click()
    print("Цвет выбран")

    # комментарий
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(input_comment)
    ).send_keys("Привезти к двери")
    print("Комментарий введён")

    time.sleep(0.5)

    make_btn = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(btn_make_order)
    )
    driver.execute_script("arguments[0].click();", make_btn)
    print("Кнопка 'Заказать' нажата")

    # Ждём появления самого модального окна
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'Order_Modal')]"))
    )
    print("Модальное окно появилось")

    # подтверждаем
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(btn_confirm_yes)
    ).click()
    print("Заказ подтверждён")

    # проверяем, что появилось окно успеха
    success = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(success_msg)
    )
    print(f"Готово: {success.text}")

    time.sleep(5)

finally:
    driver.quit()
    print("Браузер закрыт.")