from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import settings
import allure


class AuthPage(BasePage):
    # Реальные локаторы на основе анализа сайта
    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        ".header-menu__item .chg-app-button"
    )  # Кнопка входа в меню
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    USER_ICON = (
        By.CSS_SELECTOR,
        ".header-menu__item--profile"
    )  # Иконка профиля после входа
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")

    @allure.step("Открыть страницу авторизации")
    def open_auth_page(self) -> None:
        self.open(settings.BASE_URL)
        import time
        time.sleep(3)

        # Ищем кнопку входа в меню
        self.click(self.LOGIN_BUTTON)
        time.sleep(2)

    @allure.step("Ввести email: {email}")
    def enter_email(self, email: str) -> None:
        self.send_keys(self.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str) -> None:
        self.send_keys(self.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку входа")
    def submit_login(self) -> None:
        self.click(self.SUBMIT_BUTTON)
        import time
        time.sleep(3)

    @allure.step("Выполнить вход с email: {email}")
    def login(self, email: str, password: str) -> None:
        self.open_auth_page()
        self.enter_email(email)
        self.enter_password(password)
        self.submit_login()

    @allure.step("Проверить успешный вход")
    def is_logged_in(self) -> bool:
        import time
        time.sleep(2)
        return self.is_element_visible(self.USER_ICON)
