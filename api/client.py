import requests
from typing import Optional, Dict
import allure
import pickle
import os
from config.settings import settings


class APIClient:
    def __init__(self, base_url: str = settings.API_BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.token: Optional[str] = None

        # Загружаем куки из файла
        self._load_cookies()

        # Добавляем заголовки
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "ru-RU,ru;q=0.9",
            "Origin": settings.BASE_URL,
            "Referer": f"{settings.BASE_URL}/",
        })

    def _load_cookies(self) -> None:
        """Загружает куки из файла"""
        try:
            if os.path.exists("cookies.pkl"):
                with open("cookies.pkl", "rb") as f:
                    cookies = pickle.load(f)
                    for cookie in cookies:
                        self.session.cookies.set(
                            cookie['name'], cookie['value']
                        )
                print(f"✅ Загружено {len(cookies)} кук")
        except Exception as e:
            print(f"❌ Ошибка загрузки кук: {e}")

    def _safe_json(self, response):
        """Безопасное получение JSON из ответа"""
        try:
            return response.json()
        except Exception:
            return {"text": response.text}

    @allure.step("GET запрос к {endpoint}")
    def get(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.get(url)

    @allure.step("POST запрос к {endpoint}")
    def post(
        self,
        endpoint: str,
        data: Optional[Dict] = None
    ) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.post(url, json=data)

    @allure.step("DELETE запрос к {endpoint}")
    def delete(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.delete(url)
