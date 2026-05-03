# 🚀 To-Do API (Flask + JWT)

Простой, но полноценный REST API для управления задачами с аутентификацией пользователей.

---

## 📌 О проекте

Этот проект — backend-приложение на Python, которое реализует:

* регистрацию и авторизацию пользователей
* работу с задачами (CRUD)
* защиту маршрутов с помощью JWT

Проект создан как учебный, но приближен к реальной backend-разработке.

---

## ⚙️ Стек технологий

* Python
* Flask
* Flask-SQLAlchemy
* SQLite
* JWT (flask-jwt-extended)
* Werkzeug (хеширование паролей)

---

## 🔐 Аутентификация

Используется JWT (JSON Web Token):

1. Пользователь регистрируется
2. Логинится
3. Получает токен
4. Использует его для доступа к защищённым маршрутам

---

## 📡 API Эндпоинты

### 👤 Auth

#### 🔹 Регистрация

POST `/register`

```json
{
  "username": "test",
  "password": "1234"
}
```

---

#### 🔹 Логин

POST `/login`

```json
{
  "username": "test",
  "password": "1234"
}
```

📥 Ответ:

```json
{
  "token": "your_jwt_token"
}
```

---

## 📝 Tasks (требуют токен)

⚠️ Все запросы ниже требуют заголовок:

```
Authorization: Bearer <your_token>
```

---

### 🔹 Создать задачу

POST `/tasks`

```json
{
  "title": "Учить Flask",
  "description": "Сделать API проект"
}
```

---

### 🔹 Получить все задачи

GET `/tasks`

---

### 🔹 Получить одну задачу

GET `/tasks/{id}`

---

### 🔹 Обновить задачу

PUT `/tasks/{id}`

```json
{
  "title": "Обновлённая задача",
  "completed": true
}
```

---

### 🔹 Удалить задачу

DELETE `/tasks/{id}`

---

## ▶️ Запуск проекта

### 1. Клонировать репозиторий

```bash
git clone https://github.com/yourusername/todo-api.git
cd todo-api
```

---

### 2. Создать виртуальное окружение

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
```

---

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

---

### 4. Запустить сервер

```bash
python app.py
```

---

📍 Сервер будет доступен по адресу:
http://127.0.0.1:5000/

---

## 🧪 Тестирование

Для тестирования API можно использовать:

* Postman
* Insomnia

---

## 📂 Структура проекта

```
todo_api/
│
├── app.py
├── database.py
├── models.py
├── routes.py
├── requirements.txt
└── README.md
```

---

## 💡 Возможные улучшения

* роли пользователей (admin/user)
* деплой (Render / Railway)
* Docker
* PostgreSQL вместо SQLite

---

## 👩‍💻 Автор

**Amanda Adyrbekova**

---

## ⭐️ Поддержка

Если проект понравился — поставь ⭐️ на GitHub 😉
