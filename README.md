# 🚀 Futurama API — Test Project

Проект автотестов для публичного REST API [futuramaapi.com](https://futuramaapi.com).  
Реализован в учебно-демонстрационных целях как часть портфолио QA Automation Engineer.

---

## 📋 Что тестируется

| Группа           | Endpoint                        | Описание                                      |
|------------------|---------------------------------|-----------------------------------------------|
| Characters       | `GET /api/characters/random`    | Получение случайного персонажа                |
| Characters       | `GET /api/characters/{id}`      | Получение персонажа по ID                     |
| Users            | `POST /api/users`               | Регистрация нового пользователя               |
| Auth             | `POST /api/token`               | Авторизация (получение JWT-токена)            |

---

## 🛠 Стек

- **Python 3.11+**
- **pytest** — фреймворк тестирования
- **httpx** — HTTP-клиент
- **vedro** — сценарный подход к тестам
- **Allure** — отчёты о прохождении тестов
- **JSON Schema** — валидация структуры ответов

---

## 📁 Структура проекта

```
API_tests_project/
├── client/
│   └── api_client.py        # HTTP-клиент, базовые методы
├── methods/
│   ├── characters.py        # Методы для /characters
│   └── users.py             # Методы для /users и /token
├── tests/
│   ├── test_characters.py   # Тесты персонажей
│   └── test_auth.py         # Тесты авторизации и регистрации
├── schemas/
│   └── character.json       # JSON Schema для валидации
├── allure-results/          # Результаты для Allure (gitignored)
├── requirements.txt
└── README.md
```

---

## ⚙️ Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/sprbitter/API_tests_project.git
cd API_tests_project
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

### 3. Запустить тесты

```bash
pytest tests/ -v
```

### 4. Запустить тесты с генерацией Allure-отчёта

```bash
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

---

## 📊 Отчёт Allure

После запуска `allure serve` откроется браузер с интерактивным отчётом:

- Список пройденных / упавших тестов
- Шаги выполнения каждого теста
- Запрос и ответ API для каждого сценария

---

## ✅ Покрытые сценарии

**Персонажи**
- Получение случайного персонажа — проверка статуса 200 и структуры ответа по JSON Schema
- Получение персонажа по валидному ID — проверка корректности данных
- Получение персонажа по невалидному ID — проверка статуса 404

**Регистрация**
- Успешное создание нового пользователя
- Повторная регистрация с тем же email — проверка статуса 409

**Авторизация**
- Успешная авторизация — получение JWT-токена
- Авторизация с неверным паролем — проверка статуса 401

---

## 👤 Автор

**Кирилл Забудский** — Middle QA Automation Engineer  
Telegram: [@sprbitter](https://t.me/sprbitter)  
Email: k.zabudskii@gmail.com
