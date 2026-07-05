from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element, \
    text_to_be_present_in_element_attribute
from src.helpers.opening_site import OpeningSite
import allure


@allure.feature("Тестирование оформления заказа")
class TestOrder(OpeningSite):

    @allure.title("Тестирование оформления заказа")
    def test_make_order(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.register("#menu-primary-menu li:nth-of-type(7) > a")

        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()

        actions.make_order(".wc-proceed-to-checkout a")

        with allure.step("Проверка, что открывшаяся страница содержит информацию о получении заказа"):
            assert text_to_be_present_in_element(
                locator=(By.XPATH, ".post-title"),
                text_="Заказ получен"
            )

    @allure.title("Тестирование оформления невалидного заказа")
    def test_make_invalid_order(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.register("#menu-primary-menu li:nth-of-type(7) > a")

        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Переход к оформлению заказа"):
            selenium.find_element(By.CSS_SELECTOR, ".wc-proceed-to-checkout a").click()
        with allure.step("Нажатие на 'Оформить заказ' без заполнения полей"):
            selenium.find_element(By.CSS_SELECTOR, "#place_order").click()
        with allure.step("Проверка появления блока с ошибками"):
            assert text_to_be_present_in_element_attribute(
                locator=(By.CSS_SELECTOR, ".woocommerce-error"),
                attribute_="role",
                text_="alert"
            )
