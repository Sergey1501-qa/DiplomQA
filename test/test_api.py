import allure


@allure.story("API Доступность")
@allure.title("Проверка доступности API")
def test_api_availability(api_client):
    """Проверка, что API отвечает"""
    response = api_client.get("/api/v1/products")
    assert response.status_code == 200, \
        f"API не доступен: {response.status_code}"
    assert "ok" in response.text.lower(), "Неверный ответ от API"


@allure.story("API Категории")
@allure.title("Получение списка категорий")
def test_api_categories(api_client):
    """Проверка получения категорий"""
    response = api_client.get("/api/v1/categories")
    assert response.status_code == 200
    assert response.text, "Пустой ответ"


@allure.story("API Бестселлеры")
@allure.title("Получение списка бестселлеров")
def test_api_bestsellers(api_client):
    """Проверка получения бестселлеров"""
    response = api_client.get("/api/v1/bestsellers")
    assert response.status_code == 200


@allure.story("API Корзина")
@allure.title("Получение содержимого корзины")
def test_api_get_cart(api_client):
    """Проверка получения корзины"""
    response = api_client.get("/api/v1/cart")
    assert response.status_code == 200
    assert response.text, "Пустой ответ от API корзины"


@allure.story("API Поиск")
@allure.title("Поиск товаров")
def test_api_search(api_client):
    """Проверка поиска товаров"""
    response = api_client.get("/api/v1/products/search?query=книга")
    assert response.status_code == 200
