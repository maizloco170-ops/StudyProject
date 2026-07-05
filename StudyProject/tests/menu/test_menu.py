from selenium import webdriver
from selenium.webdriver.common.by import By
from src.helpers.opening_site import OpeningSite
import allure


@allure.feature("Тестирование действий с меню")
class TestMenu(OpeningSite):

    @allure.title("Тестирование меню")
    def test_menu(self, selenium, go_to_site, actions):
        actions.go_to_desserts("#menu-primary-menu li:nth-of-type(2) > a")

        with allure.step("Проверка перехода на страницу с десертами"):
            assert selenium.title == "Десерты — Pizzeria"

    @allure.title("Тестирование фильтрации меню")
    def test_filter_menu(self, selenium, go_to_site, actions):
        actions.go_to_desserts("#menu-primary-menu li:nth-of-type(2) > a")

        with allure.step("Сдвигание слайдер максимальной цены на значение 130"):
            sl = selenium.find_element(By.CSS_SELECTOR, ".ui-slider span:last-child")
            action_chains = webdriver.ActionChains(selenium)
            action_chains.click_and_hold(sl).move_by_offset(xoffset=-250, yoffset=0).perform()
            action_chains.release().perform()
        with allure.step("Применение фильтра"):
            selenium.find_element(By.XPATH, "(//button)[3]").click()
        with allure.step("Проверка, что у оставшегося товара цена меньше или равна 130"):
            el = selenium.find_element(By.CSS_SELECTOR, ".product bdi")
            assert el.text <= "130,00"
