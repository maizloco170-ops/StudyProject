from selenium.webdriver.common.by import By
from src.helpers.opening_site import OpeningSite
import allure


@allure.feature("Тестирование использования промокода")
class TestCoupon(OpeningSite):

    @allure.title("Тестирование применения промокода")
    def test_send_coupon(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.use_coupon("givemehalyava")

        with allure.step("Проверка изменения стоимости заказа"):
            cost = selenium.find_element(By.CSS_SELECTOR, ".order-total bdi")
            assert cost.text == "895,50₽"

    @allure.title("Тестирование применения несуществующего промокода")
    def test_send_invalid_coupon(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.use_coupon("DC120")

        with allure.step("Проверка, что стоимость не изменилась"):
            cost = selenium.find_element(By.CSS_SELECTOR, ".order-total bdi")
            assert cost.text == "995,00₽"

    @allure.title("Тестирование перехвата запроса с промокодом")
    def test_unavailable_coupon(self, page):
        with allure.step("Переход на страницу пиццы 'Как у бабушки'"):
            page.goto("https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-%d0%ba%d0%b0%d0%ba-%d1%83-%d0%b1%d0%b0%d0%b1%d1%83%d1%88%d0%ba%d0%b8/")  # noqa
        with allure.step("Перехват запроса с промокодом"):
            page.route("**/?wc-ajax=apply_coupon", lambda route: route.abort())
        with allure.step("Добавление пиццы в корзину"):
            page.locator("[name='add-to-cart']").click()
        with allure.step("Переход в корзину"):
            page.locator("#menu-primary-menu li:nth-of-type(6) > a").click()
        with allure.step("Применение промокода"):
            page.locator("[name='coupon_code']").fill("givemehalyava")
            page.locator("[name='apply_coupon']").click()
        with allure.step("Ожидание обновления стоимости"):
            page.wait_for_timeout(5000)
        with allure.step("Проверка, что стоимость не изменилась"):
            cost = page.locator(".order-total bdi")
            assert cost.inner_text() == "480,00₽"

    @allure.title("Тестирование применения промокода ко второму заказу")
    def test_send_coupon_twice(self, selenium, go_to_site, actions):
        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.register("#menu-primary-menu li:nth-of-type(7) > a")

        actions.use_coupon("givemehalyava")

        actions.make_order(".wc-proceed-to-checkout a")

        with allure.step("Переход на главную"):
            selenium.find_element(By.CSS_SELECTOR, "#menu-primary-menu li:first-child > a").click()

        with allure.step("Добавление первой пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(6)", "[href='?add-to-cart=421']")
        with allure.step("Добавление второй пиццы в корзину"):
            actions.add_pizza("li:nth-of-type(7)", "[href='?add-to-cart=423']")

        actions.use_coupon("givemehalyava")

        with allure.step("Проверка, что стоимость не изменилась"):
            cost = selenium.find_element(By.CSS_SELECTOR, ".order-total bdi")
            assert cost.text == "995,00₽"
