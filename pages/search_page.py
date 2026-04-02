from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class SearchPage(BasePage):
    # Реальные локаторы на основе анализа
    SEARCH_INPUT = (
        By.CSS_SELECTOR,
        "input[type='text']"
    )  # Общий селектор для поиска
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    PRODUCT_CARD = (By.CSS_SELECTOR, ".product-card")  # Карточка товара
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product-card__title")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-card__price")
    NO_RESULTS_MESSAGE = (By.CSS_SELECTOR, ".catalog-empty")
    SEARCH_RESULTS = (By.CSS_SELECTOR, ".catalog-grid")

    @allure.step("Ввести поисковый запрос: {query}")
    def enter_search_query(self, query: str) -> None:
        self.send_keys(self.SEARCH_INPUT, query)

    @allure.step("Нажать кнопку поиска")
    def click_search(self) -> None:
        self.click(self.SEARCH_BUTTON)

    @allure.step("Выполнить поиск: {query}")
    def search(self, query: str) -> None:
        self.enter_search_query(query)
        self.click_search()
        import time
        time.sleep(3)

    @allure.step("Получить количество результатов")
    def get_results_count(self) -> int:
        try:
            return len(self.driver.find_elements(*self.PRODUCT_CARD))
        except Exception:
            return 0

    @allure.step("Проверить наличие товара в результатах")
    def is_product_in_results(self, product_name: str) -> bool:
        try:
            products = self.driver.find_elements(*self.PRODUCT_TITLE)
            for product in products:
                if product_name.lower() in product.text.lower():
                    return True
            return False
        except Exception:
            return False
