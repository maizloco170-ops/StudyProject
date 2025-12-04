class Test:
    def test_check_title(self, set_up_browser): # тест-заглушка
        driver = set_up_browser
        driver.get("https://skillbox.ru/")
        assert "Skillbox – образовательная платформа с онлайн-курсами." == driver.title
        driver.quit()
