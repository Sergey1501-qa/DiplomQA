import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()


class Settings:
    # Базовые URL
    BASE_URL = "https://www.chitai-gorod.ru"
    API_BASE_URL = "https://api.chitai-gorod.ru"

    # Тестовые данные из переменных окружения
    TEST_EMAIL = os.getenv("TEST_EMAIL", "test@example.com")
    TEST_PASSWORD = os.getenv("TEST_PASSWORD", "password123")
    TEST_PHONE = os.getenv("TEST_PHONE", "9999999999")

    # Таймауты
    DEFAULT_TIMEOUT = 10
    IMPLICIT_WAIT = 5

    # Браузеры для тестирования
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"


settings = Settings()
