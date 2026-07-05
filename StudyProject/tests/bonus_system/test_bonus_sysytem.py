from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from src.helpers.opening_site import OpeningSite
import allure
import time
from selenium.webdriver.support.expected_conditions import alert_is_present, text_to_be_present_in_element, \
    text_to_be_present_in_element_attribute


@allure.feature("Тестирование бонусной системы")
class TestBonusSystem(OpeningSite):

    @allure.title("Тестирование регистрации в бонусной программе")
    def test_bonus_system_register(self, selenium, go_to_site):
        with allure.step("Переход в раздел бонусной программы"):
            selenium.find_element(By.CSS_SELECTOR, "#menu-primary-menu li:nth-of-type(9) > a").click()
        with allure.step("Заполнение полей"):
            selenium.find_element(By.CSS_SELECTOR, ".content-page p:nth-of-type(1) input").send_keys("Иван")
            selenium.find_element(By.CSS_SELECTOR, ".content-page p:nth-of-type(2) input").send_keys("77777777777")
        with allure.step("Проверка валидации полей"):
            assert text_to_be_present_in_element_attribute(
                locator=(By.CSS_SELECTOR, ".content-page p:nth-of-type(1) input"),
                attribute_="autocomplete",
                text_="username"
            )
            assert text_to_be_present_in_element_attribute(
                locator=(By.CSS_SELECTOR, ".content-page p:nth-of-type(2) input"),
                attribute_="autocomplete",
                text_="tel"
            )
        with allure.step("Нажатие на кнопку 'Оформить карту'"):
            selenium.find_element(By.CSS_SELECTOR, ".woocommerce-form-register__submit").click()
        with allure.step('Ожидание появления уведомления'):
            WebDriverWait(selenium, 10).until(alert_is_present())
        with allure.step('Закрытие уведомления'):
            selenium.switch_to.alert.accept()
        with allure.step('Ожидание прогрузки страницы'):
            time.sleep(10)
        with allure.step("Проверка появления сообщения об оформлении карты"):
            assert text_to_be_present_in_element(
                locator=(By.XPATH, "#bonus_main h3"),
                text_="Ваша карта оформлена!"
            )
