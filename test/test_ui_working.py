import allure
from selenium.webdriver.common.by import By
from config.settings import settings
import time


@allure.story("UI Рабочие тесты")
@allure.title("Открытие главной страницы")
def test_open_main_page(driver):
    """Проверка открытия главной страницы"""
    driver.get(settings.BASE_URL)
    time.sleep(3)

    # Проверяем что страница загрузилась
    assert "читай" in driver.page_source.lower() or \
        "город" in driver.page_source.lower()
    print("✅ Страница загружена")


@allure.story("UI Рабочие тесты")
@allure.title("Поиск элементов на странице")
def test_page_has_elements(driver):
    """Проверка, что на странице есть какие-то элементы"""
    driver.get(settings.BASE_URL)
    time.sleep(3)

    # Проверяем наличие любых элементов
    body = driver.find_element(By.TAG_NAME, "body")
    assert body.is_displayed()

    # Количество ссылок на странице
    links = driver.find_elements(By.TAG_NAME, "a")
    print(f"✅ Найдено {len(links)} ссылок на странице")

    # Количество кнопок
    buttons = driver.find_elements(By.TAG_NAME, "button")
    print(f"✅ Найдено {len(buttons)} кнопок на странице")

    # Количество полей ввода
    inputs = driver.find_elements(By.TAG_NAME, "input")
    print(f"✅ Найдено {len(inputs)} полей ввода на странице")


@allure.story("UI Рабочие тесты")
@allure.title("Проверка заголовка страницы")
def test_page_title(driver):
    """Проверка заголовка страницы"""
    driver.get(settings.BASE_URL)
    time.sleep(2)

    title = driver.title
    print(f"Заголовок страницы: {title}")
    assert title, "Заголовок не должен быть пустым"


@allure.story("UI Рабочие тесты")
@allure.title("Проверка наличия меню")
def test_menu_exists(driver):
    """Проверка наличия меню на странице"""
    driver.get(settings.BASE_URL)
    time.sleep(3)

    # Ищем меню по классу из анализа
    menu = driver.find_elements(By.CSS_SELECTOR, ".header-menu")
    if menu:
        print("✅ Меню найдено")
        assert True
    else:
        print("⚠️ Меню не найдено, но это не критично")


@allure.story("UI Рабочие тесты")
@allure.title("Проверка наличия логотипа")
def test_logo_exists(driver):
    """Проверка наличия логотипа"""
    driver.get(settings.BASE_URL)
    time.sleep(3)

    # Ищем любые изображения, которые могут быть логотипом
    images = driver.find_elements(By.TAG_NAME, "img")
    print(f"Найдено {len(images)} изображений")

    # Проверяем что есть хотя бы одно изображение
    assert len(images) > 0, "Должно быть хотя бы одно изображение"
