from selenium import webdriver
from faker import Faker
from selenium.webdriver.common.by import By
import allure
import time


class Actions:

    def __init__(self, selenium):
        self.selenium = selenium

    def add_pizza(self, hover_id, click_id):
        pz = self.selenium.find_element(By.CSS_SELECTOR, f"[id='accesspress_store_product-5'] {hover_id} > div")
        action_chains = webdriver.ActionChains(self.selenium)
        action_chains.move_to_element(pz).perform()
        self.selenium.find_element(By.CSS_SELECTOR, f"[aria-hidden='false'] {click_id}").click()

    def go_to_desserts(self, menu_id):
        with allure.step("Переход в раздел меню"):
            self.selenium.find_element(By.CSS_SELECTOR, f"{menu_id}").click()
        with allure.step("Переход в раздел десертов"):
            self.selenium.find_element(By.CSS_SELECTOR, "[class='product-categories'] > li > a").click()

    def use_coupon(self, coupon_name):
        with allure.step("Переход в корзину"):
            self.selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Применение промокода"):
            self.selenium.find_element(By.CSS_SELECTOR, "[name='coupon_code']").send_keys(f"{coupon_name}")
            self.selenium.find_element(By.CSS_SELECTOR, "[name='apply_coupon']").click()
        with allure.step("Ожидание обновления стоимости"):
            time.sleep(3)

    def register(self, acc_id):
        fake = Faker()
        name = fake.name()
        email = fake.email(safe=True, domain="a.b")
        password = fake.random_int(1000, 9999)
        with allure.step("Переход на страницу аккаунта"):
            self.selenium.find_element(By.CSS_SELECTOR, f"{acc_id}").click()
        with allure.step("Открывается форма регистрации, нажатие 'Зарегистрироваться'"):
            self.selenium.find_element(By.CSS_SELECTOR, ".custom-register-button").click()
        with allure.step("Заполнение полей формы регистрации рандомными валидными значениями"):
            self.selenium.find_element(By.XPATH, "//*[@class='content-page']//input").send_keys(name)
            self.selenium.find_element(By.XPATH, "(//*[@class='content-page']//input)[2]").send_keys(email)
            self.selenium.find_element(By.XPATH, "(//*[@class='content-page']//input)[3]").send_keys(password)
        with allure.step("Нажатие 'Зарегистрироваться'"):
            self.selenium.find_element(By.CSS_SELECTOR, ".woocommerce-Button").click()

    def make_order(self, page_id):
        with allure.step("Переход к оформлению заказа"):
            self.selenium.find_element(By.CSS_SELECTOR, f"{page_id}").click()
        with allure.step("Заполнение деталей заказа валидными данными"):
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(1) input").send_keys("Иван")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(2) input").send_keys("Иванов")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(4) input").send_keys("Московская 1")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(5) input").send_keys("Москва")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(6) input").send_keys("Московская")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(7) input").send_keys("111111")
            self.selenium.find_element(By.CSS_SELECTOR, ".col-1 p:nth-of-type(8) input").send_keys("77777777777")
        with allure.step("Указание даты доставки на завтра"):
            self.selenium.find_element(By.CSS_SELECTOR, "#order_date_field input").send_keys("23122025")
        with allure.step("Выбор способа оплаты 'Оплата при получении'"):
            self.selenium.find_element(By.CSS_SELECTOR, "#payment_method_cod").click()
        with allure.step("Отметка в чекбоксе согласия с правилами сайта"):
            self.selenium.find_element(By.CSS_SELECTOR, "[type='checkbox']").click()
        with allure.step("Нажатие на 'Оформить заказ'"):
            self.selenium.find_element(By.CSS_SELECTOR, ".alt").click()
