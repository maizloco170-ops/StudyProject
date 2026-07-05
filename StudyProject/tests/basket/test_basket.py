from selenium.webdriver.common.by import By
from src.helpers.opening_site import OpeningSite
import allure
import time


@allure.feature("Тестирование корзины")
class TestBasket(OpeningSite):

    @allure.title("Тестирование изменения количества товаров в корзине")
    def test_change(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")
        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Увеличение количества пицц 'Рай' до 2"):
            quantity = selenium.find_element(By.CSS_SELECTOR, "tr input")
            quantity.clear()
            quantity.click()
            quantity.send_keys("2")
        with allure.step("Обновление корзины"):
            selenium.find_element(By.NAME, "update_cart").click()
        with allure.step("Ожидание обновления стоимости"):
            time.sleep(3)
        with allure.step("Проверка изменения стоимости заказа"):
            cost = selenium.find_element(By.CSS_SELECTOR, ".order-total bdi")
            assert cost.text == "1510,00₽"

    @allure.title("Тестирование удаления товара из корзины")
    def test_delete(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")
        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Удаление пиццы 'Рай' из корзины"):
            selenium.find_element(By.CSS_SELECTOR, ".product-remove a").click()
        with allure.step("Ожидание обновления стоимости"):
            time.sleep(3)
        with allure.step("Проверка изменения стоимости заказа"):
            cost = selenium.find_element(By.CSS_SELECTOR, ".order-total bdi")
            assert cost.text == "480,00₽"
