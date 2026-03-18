import pickle
from datetime import datetime

# Ваши куки из браузера
cookies_data = [
    {
        "name": "__ddg1_",
        "value": "FZA7ThCJiBxmHVfxLBLW",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2026, 10, 31, 12, 32, 44).timestamp(),
        "secure": True,
        "httpOnly": False
    },
    {
        "name": "__ddg10_",
        "value": "1773765909",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2026, 3, 17, 17, 5, 9).timestamp(),
        "secure": False,
        "httpOnly": False
    },
    {
        "name": "__ddg8_",
        "value": "PI3eygXLM9QhD9cB",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2026, 3, 17, 17, 5, 9).timestamp(),
        "secure": False,
        "httpOnly": False
    },
    {
        "name": "__ddg9_",
        "value": "85.249.20.204",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2026, 3, 17, 17, 5, 9).timestamp(),
        "secure": False,
        "httpOnly": False
    },
    {
        "name": "__dpx_uid",
        "value": "2-dbbxnljz-mmuuaeym",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2027, 4, 21, 16, 44, 48).timestamp(),
        "secure": True,
        "httpOnly": False
    },
    {
        "name": "__P__wuid",
        "value": "901f111d954fa121fd7c123293b9eaae",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2026, 12, 5, 12, 32, 46).timestamp(),
        "secure": True,
        "httpOnly": False
    },
    {
        "name": "__sgml_uid",
        "value": "1-nroe07bu-mjb15qlu",
        "domain": ".chitai-gorod.ru",
        "path": "/",
        "expiry": datetime(2027, 4, 21, 16, 44, 48).timestamp(),
        "secure": True,
        "httpOnly": False
    }
]

# Сохраняем куки в файл
with open("cookies.pkl", "wb") as f:
    pickle.dump(cookies_data, f)

print(f"✅ Создан файл cookies.pkl с {len(cookies_data)} куками")
print("\nКуки сохранены:")
for cookie in cookies_data:
    print(f"  - {cookie['name']}: {cookie['value'][:10]}...")
