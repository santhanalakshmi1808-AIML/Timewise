# TimeWise

A full-stack personal time tracking and productivity web application built with **FastAPI**, **SQLAlchemy**, **SQLite**, **JWT Authentication**, and a lightweight vanilla **HTML/JS** frontend.

## Features
- User registration and login with `bcrypt` password hashing and JWT bearer tokens
- Protected user-scoped Activity CRUD APIs (`POST /activities/`, `GET /activities/`, `DELETE /activities/{id}`)
- Interactive Swagger API documentation (`/docs`)
- Clean single-page web UI (`/`) with total activity count and total minutes summary

## Tech Stack
- **Backend:** FastAPI, Uvicorn, Pydantic
- **Database & ORM:** SQLite, SQLAlchemy
- **Auth:** python-jose (JWT), passlib (bcrypt)
- **Frontend:** HTML, CSS, Vanilla JavaScript

## Project Structure
```text
TimeWise/
├── backend/
│   ├── app/
│   │   ├── activities.py
│   │   ├── auth.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── security.py
│   └── requirements.txt
└── web/
    └── index.html