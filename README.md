
# Task Planner
> Вебсервіс для планування, контролю виконання завдань та аналізу продуктивності користувачів.



# Автор

* Приходько Данило Олегович
* **Група:** ФеП-43 Високопродуктивний комп'ютинг
* **Керівник:** Професор Рендзіняк Сергій Йосипович
* **Дата виконання:** 29.05.2026



# Мета та завдання дипломної роботи

## Мета

Розробити вебсервіс для планування та контролю виконання завдань із підтримкою авторизації користувачів, збереженням даних та формуванням статистики продуктивності.

## Завдання

1. провести аналіз предметної області;
2. дослідити існуючі системи керування завданнями;
3. спроєктувати архітектуру вебсервісу;
4. реалізувати клієнтську та серверну частини;
5. реалізувати систему авторизації;
6. реалізувати REST API;
7. реалізувати систему роботи із задачами;
8. реалізувати статистику продуктивності.


# Загальна інформація

| Параметр    | Значення                |
| ----------- | ----------------------- |
| Тип проєкту | Вебсервіс               |
| Backend     | Python + FastAPI        |
| Frontend    | HTML + CSS + JavaScript |
| База даних  | MySQL                   |
| ORM         | SQLAlchemy              |
| Авторизація | JWT                     |



# Функціонал

1. Реєстрація користувачів
2. Авторизація користувачів
3. Створення задач
4. Завершення задач
5. Формування статистики продуктивності
6. Ізоляція задач між користувачами
7. REST API для взаємодії frontend/backend



# Структура проєкту

```text
backend/

main.py

auth.py

crud.py

database.py

models.py

schemas.py

security.py

stats.py


frontend/

index.html

style.css

script.js
```



# Запуск проєкту

## 1. Встановлення залежностей

```bash
pip install fastapi

pip install uvicorn

pip install sqlalchemy

pip install pymysql

pip install python-jose

pip install passlib[bcrypt]

pip install python-multipart
```

---

## 2. Створення бази даних

```sql
CREATE DATABASE taskplanner;
```

---

## 3. Запуск backend

```bash
cd backend

uvicorn main:app --reload
```

---

## 4. Запуск frontend

```text
Відкрити index.html
```

---

# API

## Реєстрація

POST `/auth/register`

```json
{

"email":"user@test.com",

"password":"123456"

}
```

---

## Авторизація

POST `/auth/login`

```text
username=user@test.com

password=123456
```

---

## Створення задачі

POST `/tasks`

```json
{

"title":"Task",

"description":"Description",

"priority":"high"

}
```

---

## Отримання задач

GET `/tasks`

---

## Завершення задачі

POST `/tasks/{id}/complete`

---

## Статистика

GET `/stats`

---

# Інструкція користувача

### Реєстрація

Створити нового користувача.

### Авторизація

Увійти у систему.

### Робота із задачами

1. створення задач;
2. перегляд списку задач;
3. завершення задач;
4. перегляд статистики.



# Screenshots

* Головна сторінка
* Реєстрація
* Авторизація
* Список задач
* Створення задач
* Статистика
* Swagger API



# Типові проблеми

| Проблема                  | Рішення                |
| ------------------------- | ---------------------- |
| Database connection error | перевірити MySQL       |
| JWT error                 | перевірити token       |
| CORS error                | перевірити middleware  |
| Empty task list           | перевірити авторизацію |



# Використані технології

* FastAPI
* SQLAlchemy
* MySQL
* JWT
* HTML
* CSS
* JavaScript
* Fetch API
* Uvicorn

```
```
# Screenshots

## Реєстрація

![Reg](screenshots/Reg.png)

## Авторизація

![Login](screenshots/Log.png)

## Список задач

![CreateTasks](screenshots/Create.png)

## Статистика

![Tasks](screenshots/Tasks.png)