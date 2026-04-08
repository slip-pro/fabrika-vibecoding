# ====================================================
# ВЕРСИЯ 5: БЭКЕНД (СЕРВЕР) НА PYTHON
#
# В v4 фронтенд общался с Supabase напрямую.
# Это работает для простых случаев, но:
# - как проверить данные ДО сохранения?
# - как отправить email после регистрации?
# - как уведомить Telegram-бота?
# - как посчитать скидку по промокоду?
#
# Для этого нужен БЭКЕНД — серверная программа,
# которая стоит между пользователем и базой данных.
#
# Обратите внимание: это Python, а не JavaScript.
# Фронтенд и бэкенд — разные программы,
# и могут быть на разных языках.
#
# Установка: pip install flask supabase requests python-dotenv
# Запуск:    python server.py
# Открыть:   http://localhost:3000
# ====================================================

import os
from flask import Flask, request, jsonify, send_file
from supabase import create_client
from dotenv import load_dotenv
import requests as http_requests

# Загружаем секреты из файла .env
load_dotenv()

app = Flask(__name__)

# --- Подключение к Supabase ---
SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_KEY = os.environ["SUPABASE_KEY"]

db = create_client(SUPABASE_URL, SUPABASE_KEY)

# --- Telegram-бот для уведомлений ---
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")

MAX_SPOTS = 42


def notify_telegram(name, email):
    """Отправить уведомление в Telegram о новой регистрации"""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("[TELEGRAM] Токен не настроен, пропускаем")
        return

    spots = MAX_SPOTS - len(db.table("registrations").select("id").execute().data)
    text = f"🎉 Новая регистрация на Фабрику вайб-кодинга!\n\nИмя: {name}\nEmail: {email}\nОсталось мест: {spots}"
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    try:
        http_requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": text})
        print("[TELEGRAM] Уведомление отправлено")
    except Exception as e:
        print(f"[TELEGRAM] Ошибка: {e}")


# --- Главная страница ---
@app.route("/")
def index():
    return send_file("index.html")


# --- API: Получить список регистраций ---
@app.route("/api/registrations", methods=["GET"])
def get_registrations():
    result = db.table("registrations").select("*").order("created_at").execute()

    registrations = result.data
    total = len(registrations)

    print(f"[СЕРВЕР] GET /api/registrations → {total} записей из Supabase")

    return jsonify({
        "registrations": registrations,
        "spotsLeft": MAX_SPOTS - total,
        "total": total,
    })


# --- API: Новая регистрация ---
@app.route("/api/registrations", methods=["POST"])
def create_registration():
    data = request.get_json()

    # === ВАЛИДАЦИЯ (это и есть смысл бэкенда!) ===

    if not data or not data.get("name") or not data.get("email"):
        print("[СЕРВЕР] ОШИБКА: пустые данные")
        return jsonify({"error": "Имя и email обязательны"}), 400

    count = db.table("registrations").select("id", count="exact").execute()
    if count.count >= MAX_SPOTS:
        print(f"[СЕРВЕР] ОШИБКА: все {MAX_SPOTS} мест заняты")
        return jsonify({"error": "Все места заняты"}), 400

    existing = db.table("registrations").select("id").eq("email", data["email"]).execute()
    if existing.data:
        print(f"[СЕРВЕР] ОШИБКА: {data['email']} уже зарегистрирован")
        return jsonify({"error": "Этот email уже зарегистрирован"}), 400

    # === СОХРАНЕНИЕ В SUPABASE ===
    result = db.table("registrations").insert({
        "name": data["name"],
        "email": data["email"],
        "phone": data.get("phone", ""),
    }).execute()

    registration = result.data[0]
    print(f"[СЕРВЕР] Новая регистрация: {registration['name']} ({registration['email']})")

    # === БИЗНЕС-ЛОГИКА ===
    notify_telegram(data["name"], data["email"])

    new_count = db.table("registrations").select("id", count="exact").execute()

    return jsonify({
        "message": "Регистрация успешна",
        "registration": registration,
        "spotsLeft": MAX_SPOTS - new_count.count,
    }), 201


# Запуск сервера
if __name__ == "__main__":
    print()
    print("=================================")
    print("  Сервер запущен! (Python + Flask)")
    print("  База данных: Supabase (PostgreSQL)")
    print("  Откройте: http://localhost или http://127.0.0.1")
    print("=================================")
    print()
    print("API endpoints:")
    print("  GET  /api/registrations  — список регистраций из Supabase")
    print("  POST /api/registrations  — новая регистрация (с валидацией!)")
    print()

    app.run(host='0.0.0.0', port=80, debug=True)
