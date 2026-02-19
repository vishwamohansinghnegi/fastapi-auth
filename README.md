# Containerized FastAPI Auth Service

## 1. Overview

This is a production-ready Authentication & Authorization Microservice. It implements a REST API for user registration, secure login via **OAuth2 (Password Flow)**, and **JWT token management**. The system is fully containerized and verified with an automated test suite achieving **98% code coverage**.

---

## 2. Technical Stack

* **Framework:** FastAPI
* **Database:** PostgreSQL (via Docker)
* **ORM:** SQLAlchemy
* **Security:** JWT (JSON Web Tokens) & Passlib (Bcrypt)
* **DevOps:** Docker & Docker Compose
* **Testing:** Pytest & HTTPX (Asynchronous testing)

---

## 3. Quick Start (Containerized)

The entire environment is orchestrated using Docker Compose, which manages both the API and the database.

1. **Clone the Repository** and navigate to the project root.
2. **Initialize the Environment**:
```bash
docker-compose up --build

```


*This command builds the FastAPI image and pulls the PostgreSQL container, waiting for the database to be healthy before starting the API.*
3. **Access Interactive Documentation**:
Open [http://localhost:8000/docs](https://www.google.com/search?q=http://localhost:8000/docs) to explore the Swagger UI.

---

## 4. Local Development & Testing

To run tests locally and verify your code coverage:

1. **Install Dependencies**:
```bash
pip install -r requirements.txt

```


2. **Run Automated Tests**:
```bash
python -m pytest --cov=app tests/

```


*Current Status: 1 Passed, 98% Total Coverage*

---

## 5. Functional Requirements Met

* **Phase 1: The API**: Implemented endpoints for `/auth/signup`, `/auth/login`, and a protected `/users/me` route using Bearer tokens.
* **Phase 2: Persistence**: Designed a SQLAlchemy User model with hashed password storage.
* **Phase 3: Containerization**: Multi-stage Docker build for a slim production image and Docker Compose for service orchestration.
* **Phase 4: Testing**: Achieved >80% coverage with integration tests simulating the full authentication lifecycle.

---

## 6. Project Structure

```text
.
├── app/
│   ├── auth.py          # JWT, Hashing, and Security logic
│   ├── database.py      # SQLAlchemy engine and session setup
│   ├── main.py          # FastAPI application & route definitions
│   ├── models.py        # Database ORM models
│   └── schemas.py       # Pydantic data validation
├── tests/
│   └── test_main.py     # Asynchronous integration tests
├── Dockerfile           # Multi-stage Docker image definition
├── docker-compose.yml   # Infrastructure orchestration
├── .env.example         # Template for environment variables
└── requirements.txt     # Pin-versioned project dependencies

```

---

## 7. Environment Variables

Copy `.env.example` to `.env` and adjust values as needed:

* `DATABASE_URL`: Connection string (use `db` as host inside Docker, `localhost` for local tests).
* `SECRET_KEY`: High-entropy key for JWT signatures.

---