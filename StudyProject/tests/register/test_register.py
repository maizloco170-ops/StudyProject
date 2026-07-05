from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element
from src.helpers.opening_site import OpeningSite
import allure


@allure.feature("Тестирование регистрации")
class TestRegister(OpeningSite):

    @allure.title("Тестирование регистрации")
    def test_valid_register(self, selenium, go_to_site, actions):
        actions.register("#menu-primary-menu li:nth-of-type(7) > a")
        with allure.step("Повторный переход на страницу аккаунта"):
            selenium.find_element(By.CSS_SELECTOR, "#menu-primary-menu li:nth-of-type(7) > a").click()
        with allure.step("Проверка, что теперь открылся наш аккаунт с приветствием"):
            assert text_to_be_present_in_element(
                locator=(By.CSS_SELECTOR, ".woocommerce-MyAccount-content p"),
                text_="Привет"
            )

    @allure.title("Тестирование регистрации без заполнения полей")
    def test_invalid_register(self, selenium, go_to_site):
        with allure.step("Переход на страницу аккаунта"):
            selenium.find_element(By.CSS_SELECTOR, "#menu-primary-menu li:nth-of-type(7) > a").click()
        with allure.step("Открывается форма регистрации, нажатие 'Зарегистрироваться'"):
            selenium.find_element(By.CSS_SELECTOR, ".custom-register-button").click()
        with allure.step("Нажатие 'Зарегистрироваться' без заполнения полей"):
            selenium.find_element(By.CSS_SELECTOR, ".woocommerce-Button").click()
        with allure.step("Проверка, что появилась ошибка с просьбой заполнить поля"):
            assert text_to_be_present_in_element(
                locator=(By.CSS_SELECTOR, ".content-page li"),
                text_="Пожалуйста, введите данные"
            )
