from config.settings import settings


class TestData:
    # Тестовые товары
    PRODUCTS = {
        "master_and_margarita": {
            "id": 2969106,
            "name": "Мастер и Маргарита",
            "author": "Михаил Булгаков",
            "price": 499
        },
        "idiot": {
            "id": 2969107,
            "name": "Идиот",
            "author": "Федор Достоевский",
            "price": 399
        }
    }

    # Поисковые запросы
    SEARCH_QUERIES = {
        "valid": "Мастер и Маргарита",
        "partial": "Мастер",
        "multiple_words": "война мир",
        "invalid": "qwerty123456789",
        "empty": "",
        "special_chars": "!@#$%"
    }

    # Тестовые пользователи
    USERS = {
        "valid": {
            "email": settings.TEST_EMAIL,
            "password": settings.TEST_PASSWORD
        }
    }

    # Негативные тестовые данные
    INVALID_PRODUCT_ID = 999999
    INVALID_QUANTITY = -1
