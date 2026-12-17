# FastAPI Authentication System

A full-stack user authentication system built from scratch using Python and FastAPI. This project was developed to understand backend development, REST APIs, database management and secure authentication fundamentals.

## Features

- User registration and login
- Password hashing using Argon2
- JWT-based authentication
- HttpOnly cookie-based token storage
- Protected user dashboard
- User logout
- Input validation
- Authentication-based redirects
- Environment variable management

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Password Hashing | Argon2 |
| Template Engine | Jinja2 |
| Server | Uvicorn |

## Project Structure

```text
fastapi-authentication-system/
├── static/
├── templates/
├── main.py
├── auth.py
├── database.py
├── models.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Create a `.env` file in the root directory:

```env
SECRET_KEY=your_generated_secret_key
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Authentication-based redirect |
| GET | /login | Login page |
| GET | /register | Registration page |
| GET | /dashboard | Protected dashboard |
| POST | /register | Register a new user |
| POST | /login | Authenticate a user |
| POST | /logout | Log out the current user |

Interactive API documentation is available at `/docs`.

## Learning Outcomes

Through this project, I gained practical experience with:

- REST API development
- Database sessions and ORM operations
- Dependency injection
- Password hashing and verification
- JWT creation and validation
- Frontend and backend communication
- Cookies and authentication
- Git and GitHub version control

## Security Limitations

This is an educational project intended for local development. Production deployment would require additional security measures, including HTTPS, secure cookies, CSRF protection, rate limiting and improved session management.

## Author

Harshit Saxena