from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from typing import Tuple
import allure
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)  # Увеличили до 20 секунд

    @allure.step("Открыть страницу {url}")
    def open(self, url: str) -> None:
        self.driver.get(url)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator: Tuple[str, str]):
        try:
            return self.wait.until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            print(f"❌ Элемент не найден: {locator}")
            print(f"Текущий URL: {self.driver.current_url}")
            self.driver.save_screenshot("error_screenshot.png")
            print("📸 Скриншот сохранен как error_screenshot.png")
            raise

    @allure.step("Кликнуть на элемент {locator}")
    def click(self, locator: Tuple[str, str]) -> None:
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
        except TimeoutException:
            print(f"❌ Элемент не кликабелен: {locator}")
            self.driver.save_screenshot("click_error.png")
            raise

    @allure.step("Ввести текст '{text}' в поле {locator}")
    def send_keys(self, locator: Tuple[str, str], text: str) -> None:
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
        except Exception as e:
            print(f"❌ Ошибка при вводе текста: {e}")
            raise

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator: Tuple[str, str]) -> str:
        element = self.find_element(locator)
        return element.text

    @allure.step("Проверить видимость элемента {locator}")
    def is_element_visible(self, locator: Tuple[str, str]) -> bool:
        try:
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
