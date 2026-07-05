from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element_attribute, \
    text_to_be_present_in_element
from src.helpers.opening_site import OpeningSite
import allure


@allure.feature("Тестирование действий с продуктами")
class TestProducts(OpeningSite):

    @allure.title("Тестирование работы слайдеров")
    def test_slider(self, selenium, go_to_site):
        with allure.step("Клик на правый слайдер"):
            selenium.find_element(By.CLASS_NAME, "slick-next").click()
        with allure.step("Проверка появления правой пиццы"):
            assert text_to_be_present_in_element_attribute(
                locator=(By.CSS_SELECTOR, "[id='accesspress_store_product-5'] li:nth-of-type(9)"),
                attribute_="aria-hidden",
                text_="false"
            )
        with allure.step("Клик на левый слайдер"):
            selenium.find_element(By.CLASS_NAME, "slick-prev").click()
        with allure.step("Проверка появления левой пиццы"):
            assert text_to_be_present_in_element_attribute(
                locator=(By.CSS_SELECTOR, "[id='accesspress_store_product-5'] li:nth-of-type(5)"),
                attribute_="aria-hidden",
                text_="false"
            )

    @allure.title("Тестирование добавления пицц в корзину")
    def test_add_product(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")
        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Проверка наличия пиццы 'Как у бабушки' в корзине"):
            assert text_to_be_present_in_element(
                locator=(By.XPATH, "//a[contains(text(), 'Как у бабушки')]"),
                text_="Как у бабушки"
            )
        with allure.step("Проверка наличия пиццы 'Рай' в корзине"):
            assert text_to_be_present_in_element(
                locator=(By.XPATH, "//a[contains(text(), 'Рай')]"),
                text_="Рай"
            )

    @allure.title("Тестирование перехода к описанию пиццы")
    def test_look_at_product(self, selenium, go_to_site):
        with allure.step("Нажатие на изображение пиццы 'Рай'"):
            selenium.find_element(By.CSS_SELECTOR, "[id='accesspress_store_product-5'] li:nth-of-type(7) > div").click()
        with allure.step("Проверка перехода на страницу с описанием пиццы 'Рай'"):
            assert selenium.title == "Пицца «Рай» — Pizzeria"

    @allure.title("Тестирование добавления пиццы с дополнительными опциями")
    def test_add_special_product(self, selenium, go_to_site):
        with allure.step("Нажатие на изображение пиццы 'Рай'"):
            selenium.find_element(By.CSS_SELECTOR, "[id='accesspress_store_product-5'] li:nth-of-type(7) > div").click()
        with allure.step("Выбор в селекторе сырного борта для пиццы"):
            selenium.find_element(By.NAME, "board_pack").click()
            selenium.find_element(By.CSS_SELECTOR, "[value='55.00']").click()
        with allure.step("Добавление ее в корзину"):
            selenium.find_element(By.NAME, "add-to-cart").click()
        with allure.step("Переход в корзину"):
            selenium.find_element(By.CSS_SELECTOR, "[href='http://pizzeria.skillbox.cc/cart/']").click()
        with allure.step("Проверка наличия пиццы 'Рай' с сырным бортом в корзине"):
            assert text_to_be_present_in_element(
                locator=(By.XPATH, "//td//p"),
                text_="Сырный борт"
            )
