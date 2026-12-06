# SupportDesk API

A REST API for managing internal IT support tickets, built with **Python, FastAPI, SQLAlchemy, SQLite, and Pytest**.

SupportDesk demonstrates practical backend development concepts: API design, data validation, database persistence, filtering, partial updates, error handling, automated tests, and containerization.

## Features

- Create, read, update, and delete support tickets (CRUD)
- Track ticket status: `open`, `in_progress`, `resolved`
- Set ticket priority: `low`, `medium`, `high`
- Filter by status, priority, and requester
- Pagination with `limit` and `offset`
- Request validation using Pydantic
- SQLite persistence using SQLAlchemy 2.0
- Automated API tests with an isolated in-memory test database
- Interactive API documentation with Swagger UI
- Docker support

## Tech stack

- Python 3.12+
- FastAPI
- SQLAlchemy 2.0
- SQLite
- Pydantic
- Pytest
- Docker

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/supportdesk-api.git
cd supportdesk-api
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn app.main:app --reload
```

The API is available at:

- API root: http://127.0.0.1:8000/
- Swagger documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The SQLite database file (`supportdesk.db`) is created automatically on startup.

## Example requests

### Create a ticket

```bash
curl -X POST "http://127.0.0.1:8000/tickets/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Laptop cannot connect to Wi-Fi",
    "description": "The office laptop cannot connect to the company wireless network.",
    "requester": "Alex",
    "category": "Network",
    "priority": "high"
  }'
```

### List tickets

```bash
curl "http://127.0.0.1:8000/tickets/"
```

### Filter tickets

```bash
curl "http://127.0.0.1:8000/tickets/?status=open&priority=high"
```

### Update ticket status

```bash
curl -X PATCH "http://127.0.0.1:8000/tickets/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### Delete a ticket

```bash
curl -X DELETE "http://127.0.0.1:8000/tickets/1"
```

## Run tests

```bash
pytest -v
```

Tests use a temporary in-memory SQLite database and do not modify the local development database.

## Run with Docker

```bash
docker build -t supportdesk-api .
docker run --rm -p 8000:8000 supportdesk-api
```

## API overview

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Check API and database health |
| `POST` | `/tickets/` | Create a ticket |
| `GET` | `/tickets/` | List and filter tickets |
| `GET` | `/tickets/{ticket_id}` | Retrieve a ticket |
| `PATCH` | `/tickets/{ticket_id}` | Partially update a ticket |
| `DELETE` | `/tickets/{ticket_id}` | Delete a ticket |

## Possible future improvements

- Authentication and role-based access control
- Ticket comments and activity history
- PostgreSQL support and database migrations
- Structured logging
- CI pipeline with GitHub Actions
- Frontend dashboard

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
