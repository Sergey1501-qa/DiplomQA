from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class CartPage(BasePage):
    # Локаторы
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".add-to-cart-button")
    CART_ICON = (By.CSS_SELECTOR, ".cart-icon")
    CART_COUNTER = (By.CSS_SELECTOR, ".cart-counter")
    MINI_CART = (By.CSS_SELECTOR, ".mini-cart")
    CART_ITEM = (By.CSS_SELECTOR, ".cart-item")
    ITEM_NAME = (By.CSS_SELECTOR, ".item-name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".item-price")
    ITEM_QUANTITY = (By.CSS_SELECTOR, ".item-quantity")
    ITEM_TOTAL = (By.CSS_SELECTOR, ".item-total")
    CART_TOTAL = (By.CSS_SELECTOR, ".cart-total")
    INCREASE_BUTTON = (By.CSS_SELECTOR, ".increase-quantity")
    DECREASE_BUTTON = (By.CSS_SELECTOR, ".decrease-quantity")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".remove-item")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, ".empty-cart")
    GO_TO_CART_BUTTON = (By.CSS_SELECTOR, ".go-to-cart-button")

    @allure.step("Добавить товар в корзину")
    def add_to_cart(self) -> None:
        self.click(self.ADD_TO_CART_BUTTON)

    @allure.step("Получить количество товаров в корзине")
    def get_cart_count(self) -> int:
        counter = self.find_element(self.CART_COUNTER)
        return int(counter.text) if counter.text.isdigit() else 0

    @allure.step("Открыть мини-корзину")
    def open_mini_cart(self) -> None:
        self.click(self.CART_ICON)

    @allure.step("Проверить наличие товара в мини-корзине")
    def is_item_in_mini_cart(self, item_name: str) -> bool:
        self.open_mini_cart()
        items = self.driver.find_elements(*self.ITEM_NAME)
        return any(item_name in item.text for item in items)

    @allure.step("Получить цену товара в мини-корзине")
    def get_item_price_in_mini_cart(self) -> str:
        return self.get_text(self.ITEM_PRICE)

    @allure.step("Получить общую сумму в мини-корзине")
    def get_mini_cart_total(self) -> str:
        return self.get_text(self.CART_TOTAL)

    @allure.step("Перейти на страницу корзины")
    def go_to_cart_page(self) -> None:
        self.open_mini_cart()
        self.click(self.GO_TO_CART_BUTTON)

    @allure.step("Увеличить количество товара")
    def increase_quantity(self) -> None:
        self.click(self.INCREASE_BUTTON)

    @allure.step("Уменьшить количество товара")
    def decrease_quantity(self) -> None:
        self.click(self.DECREASE_BUTTON)

    @allure.step("Удалить товар из корзины")
    def remove_item(self) -> None:
        self.click(self.REMOVE_BUTTON)

    @allure.step("Получить количество товаров на странице корзины")
    def get_cart_items_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEM))

    @allure.step("Проверить, что корзина пуста")
    def is_cart_empty(self) -> bool:
        return self.is_element_visible(self.EMPTY_CART_MESSAGE)

    @allure.step("Получить общую сумму в корзине")
    def get_cart_total(self) -> str:
        return self.get_text(self.CART_TOTAL)
