import pytest
import allure


class OpeningSite:

    @pytest.fixture()
    def go_to_site(self, selenium):
        with allure.step("Открытие тестируемой страницы"):
            selenium.maximize_window()
            selenium.get("https://pizzeria.skillbox.cc/")
