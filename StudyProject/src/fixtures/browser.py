import pytest
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions
from src.actions.actions import Actions

path_to_driver = "C:/Users/Даша/.cache/selenium/chromedriver/win64/142.0.7444.175/chromedriver.exe"


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome"
    )


@pytest.fixture()
def selenium(request):

    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        options = ChromeOptions()
        options.page_load_strategy = 'normal'
        service = Service(executable_path=path_to_driver)
        driver = Chrome(service=service, options=options)
        driver.implicitly_wait(30)
    yield driver
    driver.quit()


@pytest.fixture
def actions(selenium):
    return Actions(selenium)
