# UMT-pythonweb-hw-11

REST API для зберігання та управління контактами з аутентифікацією, авторизацією JWT, верифікацією email, CORS, rate limiting та завантаженням аватара через Cloudinary.

## Технології

- FastAPI
- SQLAlchemy + Alembic
- PostgreSQL
- Docker Compose
- JWT (python-jose)
- passlib + bcrypt
- fastapi-mail
- Cloudinary
- slowapi (rate limiting)
- CORS middleware

## Запуск

1. Скопіюйте `.env.example` у `.env` і заповніть усі змінні середовища.
2. Запустіть сервіси:

```bash
docker compose up --build
```

3. Документація API: [http://localhost:8000/docs](http://localhost:8000/docs)

## Основні ендпоінти

### Аутентифікація

| Метод | Шлях | Опис |
|-------|------|------|
| POST | `/api/auth/register` | Реєстрація (201 / 409) |
| POST | `/api/auth/login` | Вхід, повертає `access_token` (401 при помилці) |
| GET | `/api/auth/verify/{token}` | Верифікація email |

### Користувач

| Метод | Шлях | Опис |
|-------|------|------|
| GET | `/api/users/me` | Профіль поточного користувача (rate limit: 5/хв) |
| PATCH | `/api/users/me/avatar` | Оновлення аватара (Cloudinary) |

### Контакти (потрібен Bearer token)

| Метод | Шлях | Опис |
|-------|------|------|
| POST | `/api/contacts` | Створити контакт (201) |
| GET | `/api/contacts` | Список контактів користувача |
| GET | `/api/contacts/{id}` | Один контакт |
| PUT | `/api/contacts/{id}` | Оновити контакт |
| DELETE | `/api/contacts/{id}` | Видалити контакт |
| GET | `/api/contacts/search?query=` | Пошук за ім'ям, прізвищем, email |
| GET | `/api/contacts/upcoming-birthdays` | Дні народження на найближчі 7 днів |

## Авторизація

Після входу використовуйте заголовок:

```
Authorization: Bearer <access_token>
```

## Вимоги ДЗ

- Паролі хешуються (bcrypt), не зберігаються у відкритому вигляді
- Дублікат email при реєстрації → HTTP 409
- Успішна реєстрація та POST-створення ресурсів → HTTP 201
- Невірні облікові дані → HTTP 401
- JWT `access_token` для доступу до контактів
- Користувач бачить лише свої контакти
- Верифікація email через лист із JWT-посиланням
- Rate limiting на `/api/users/me`
- CORS увімкнено
- Аватар завантажується в Cloudinary
- Усі секрети в `.env`
- Docker Compose для запуску
