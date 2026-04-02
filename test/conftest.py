import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from api.client import APIClient
from config.settings import settings


def pytest_configure(config):
    """Настройка маркеров для запуска тестов"""
    config.addinivalue_line("markers", "ui: UI тесты")
    config.addinivalue_line("markers", "api: API тесты")


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания веб-драйвера"""
    with allure.step("Настройка браузера"):
        options = Options()
        if settings.HEADLESS:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)

        try:
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
        except Exception as e:
            print(f"Ошибка при использовании webdriver-manager: {e}")
            print("Пробуем стандартный ChromeDriver...")
            driver = webdriver.Chrome(options=options)

        driver.implicitly_wait(settings.IMPLICIT_WAIT)
        driver.maximize_window()

    yield driver

    with allure.step("Закрытие браузера"):
        driver.quit()


@pytest.fixture(scope="function")
def api_client():
    """Фикстура для создания API клиента"""
    with allure.step("Создание API клиента"):
        client = APIClient()

    return client


def pytest_collection_modifyitems(items):
    """Применение маркеров к тестам"""
    for item in items:
        if "test_ui" in item.nodeid:
            item.add_marker(pytest.mark.ui)
        elif "test_api" in item.nodeid:
            item.add_marker(pytest.mark.api)
