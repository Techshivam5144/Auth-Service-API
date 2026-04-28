# Auth Service API

A standalone Authentication Service built with Django and Django REST Framework. Implements a complete JWT-based auth flow suitable for use as a microservice or portfolio project.

---

## Tech Stack

- Python 3.12
- Django 6.0
- Django REST Framework
- djangorestframework-simplejwt
- django-cors-headers
- secretsguardian
- SQLite (development)

---

## Features

- User registration with email-based login
- JWT access & refresh token flow
- Token blacklisting on logout
- Profile view and update
- Change password (authenticated)
- Password reset via token (no email server needed)
- Token refresh endpoint

---

## Project Structure

```
Backend/
├── Core/               # Django project settings
├── authservice/        # Auth app (models, views, serializers)
├── urenvironment/      # Virtual environment (not committed)
├── manage.py
└── requirements.txt
```

---

## Setup & Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/auth-service-api.git
cd auth-service-api/Backend

# 2. Create and activate virtual environment
python -m venv urenvironment
urenvironment\Scripts\activate      # Windows
source urenvironment/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Start server
python manage.py runserver
```

---

## API Endpoints

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/auth/register/` | No | Register a new user |
| POST | `/api/auth/login/` | No | Login and get JWT tokens |
| POST | `/api/auth/logout/` | Yes | Blacklist refresh token |
| GET | `/api/auth/profile/` | Yes | Get logged in user profile |
| PUT | `/api/auth/profile/` | Yes | Update profile (fullname) |
| POST | `/api/auth/changepassword/` | Yes | Change password |
| POST | `/api/auth/passwordreset/` | No | Request password reset token |
| POST | `/api/auth/passwordresetconfirm/` | No | Reset password using token |
| POST | `/api/auth/tokenrefresh/` | No | Get new access token using refresh token |

---

## Authentication

All protected endpoints require a Bearer token in the Authorization header:

```
Authorization: Bearer <access_token>
```

---

## Example Requests

### Register
```json
POST /api/auth/register/
{
    "email": "user@example.com",
    "fullname": "John Doe",
    "password": "yourpassword",
    "confirmpassword": "yourpassword"
}
```

### Login
```json
POST /api/auth/login/
{
    "email": "user@example.com",
    "password": "yourpassword"
}
```

### Logout
```json
POST /api/auth/logout/
Authorization: Bearer <access_token>
{
    "refresh": "<refresh_token>"
}
```

### Change Password
```json
POST /api/auth/changepassword/
Authorization: Bearer <access_token>
{
    "oldpassword": "currentpassword",
    "newpassword": "newpassword",
    "confirmpassword": "newpassword"
}
```

### Password Reset
```json
POST /api/auth/passwordreset/
{
    "email": "user@example.com"
}

POST /api/auth/passwordresetconfirm/
{
    "token": "<token_from_above>",
    "newpassword": "newpassword",
    "confirmpassword": "newpassword"
}
```