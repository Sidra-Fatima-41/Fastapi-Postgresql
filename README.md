# FastAPI PostgreSQL Student Registrar

A full-stack student records application with a FastAPI backend, PostgreSQL database, and responsive web interface.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

## Features

- Create, view, update, and delete student records
- Search and filter students by course
- Sort records by name, age, or marks
- Paginate through results
- Automatic grade calculation based on marks
- Pydantic validation and duplicate email protection
- Swagger and ReDoc API documentation
- Responsive browser interface

## Tech Stack

- **Backend:** FastAPI, Pydantic, SQLAlchemy
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Deployment:** Docker and Docker Compose

## Project Structure

```text
.
├── main.py             # API routes and database models
├── index.html          # Web interface
├── styles.css          # Responsive application styles
├── app.js              # Frontend API client
├── docker-compose.yml  # API and PostgreSQL services
├── Dockerfile          # FastAPI container image
├── requirements.txt    # Python dependencies
└── students.json       # Example student data
```

## Quick Start with Docker

Docker Compose starts PostgreSQL and the API together.

```bash
docker compose up --build
```

Open [http://localhost:8000](http://localhost:8000) for the web interface.

- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

Stop the containers:

```bash
docker compose down
```

To remove the PostgreSQL data volume as well:

```bash
docker compose down -v
```

## Local Development

### 1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

### 2. Start PostgreSQL

Use Docker for PostgreSQL only:

```bash
docker compose up db
```

The database is exposed on host port `15432`.

### 3. Configure the database connection

Create a `.env` file in the project root:

```dotenv
DATABASE_URL=postgresql://postgres:postgres@localhost:15432/studentdb
```

### 4. Run the API

```bash
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000).

## API Overview

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/students` | List, filter, sort, and paginate students |
| `GET` | `/student/{student_id}` | Retrieve one student |
| `POST` | `/CreateStudent` | Create a student |
| `PUT` | `/UpdateStudent/{student_id}` | Update a student |
| `DELETE` | `/DeleteStudent/{student_id}` | Delete a student |

Example request:

```bash
curl -X POST http://localhost:8000/CreateStudent \
  -H "Content-Type: application/json" \
  -d '{
    "id": "S001",
    "name": "Jane Doe",
    "age": 21,
    "email": "jane@example.com",
    "course": "Python",
    "marks": 92
  }'
```

## Query Parameters

The `GET /students` endpoint supports:

| Parameter | Example | Description |
|---|---|---|
| `course` | `Python` | Filter by course name |
| `sort_by` | `marks` | Sort by `marks`, `age`, or `name` |
| `order` | `desc` | Sort direction: `asc` or `desc` |
| `page` | `1` | Page number |
| `limit` | `10` | Records per page (1–100) |
