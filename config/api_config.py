# Конфигурация API эндпоинтов
API_ENDPOINTS = {
    "auth": {
        "login": "/api/v1/auth/login",
        "register": "/api/v1/auth/register",
        "logout": "/api/v1/auth/logout"
    },
    "cart": {
        "get": "/api/v1/cart",
        "add_item": "/api/v1/cart/items",
        "update_item": "/api/v1/cart/items/{item_id}",
        "delete_item": "/api/v1/cart/items/{item_id}",
        "clear": "/api/v1/cart/clear"
    },
    "products": {
        "search": "/api/v1/products/search",
        "get": "/api/v1/products/{product_id}",
        "list": "/api/v1/products"
    }
}

# Заголовки для API запросов
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    "Content-Type": "application/json"
}
