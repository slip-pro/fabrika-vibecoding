# Фабрика вайб-кодинга — Лендинг

Сайт регистрации на тренинг «Фабрика вайб-кодинга».

## Стек

- **Фронтенд**: HTML + CSS + JavaScript
- **Бэкенд**: Python (Flask)
- **База данных**: Supabase (PostgreSQL)
- **Уведомления**: Telegram Bot API

## Как запустить

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/slip-pro/fabrika-vibecoding.git
cd fabrika-vibecoding

# 2. Создайте файл с секретами
cp .env.example .env
# Откройте .env и заполните своими значениями

# 3. Установите зависимости
pip install -r requirements.txt

# 4. Запустите сервер
python server.py

# 5. Откройте в браузере
# http://localhost:3000
```

## API

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/registrations` | Список регистраций |
| POST | `/api/registrations` | Новая регистрация |

### Пример запроса

```bash
curl -X POST http://localhost:3000/api/registrations \
  -H "Content-Type: application/json" \
  -d '{"name": "Иван", "email": "ivan@example.com"}'
```

## Структура проекта

```
fabrika-vibecoding/
├── index.html        ← Фронтенд (то, что видит пользователь)
├── server.py         ← Бэкенд на Python (серверная логика)
├── requirements.txt  ← Зависимости Python
├── .env.example      ← Шаблон файла с секретами
├── .env              ← Секреты (НЕ в Git!)
├── .gitignore        ← Файлы, которые НЕ попадают в Git
└── README.md         ← Этот файл
```

## История версий

Этот проект прошёл 7 стадий эволюции:

1. **v1** — Чистый HTML (текст и структура)
2. **v2** — Добавили CSS (внешний вид)
3. **v3** — Добавили JavaScript (интерактивность)
4. **v4** — Подключили Supabase (данные сохраняются в облачной БД)
5. **v5** — Разделили на фронтенд и бэкенд на Python (API + валидация + Telegram)
6. **v6** — Положили в GitHub (версионирование) ← вы тут
7. **v7** — Задеплоили на домен (доступно всему миру)
