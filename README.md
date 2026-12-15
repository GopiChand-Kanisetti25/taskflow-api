# TaskFlow API

A To-Do backend API with user login. Each user can see only their own tasks.

**Live demo:** https://taskflow-api-2po7.onrender.com/docs

## Features

- Sign up and log in (JWT authentication)
- Passwords stored hashed (bcrypt)
- Create, read, update, delete tasks
- PostgreSQL database

## Tech Stack

Python, FastAPI, PostgreSQL, SQLAlchemy, JWT

## Setup

1. Clone the repo:

```
git clone https://github.com/GopiChand-Kanisetti25/taskflow-api.git
cd taskflow-api
```

2. Create the environment and install packages:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. Create a PostgreSQL database named `taskflow`.

4. Create a `.env` file:

```
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/taskflow
SECRET_KEY=your-long-random-text
```

5. Run the server:

```
uvicorn main:app --reload
```

6. Open `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Path | What it does |
|--------|------|--------------|
| POST | /signup | Create an account |
| POST | /login | Get a token |
| POST | /tasks | Create a task |
| GET | /tasks | List your tasks |
| GET | /tasks/{id} | Get one task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |