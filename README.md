# OurAPI2026 - Student & Report Management REST API

A robust backend REST API built with Python and Flask to manage student and report data. Developed by **Ryhem Ben Slama**, this project features a modular architecture, Docker containerization, and comprehensive API testing using Postman.

## 🚀 Key Features

*   **RESTful Endpoints:** Full CRUD operations for Student and Report resources.
*   **Database:** Lightweight SQLite database (`OurAPI.db`) with defined schemas.
*   **Modular Architecture:** Clean separation of `models`, `resources`, and app logic for maintainability.
*   **Containerized:** Includes a `Dockerfile` for consistent deployment.
*   **API Testing:** Thoroughly tested endpoints (validation, CRUD, error handling) using Postman.

## 🛠️ Technology Stack

*   **Language:** Python (3.14)
*   **Framework:** Flask
*   **Database:** SQLite
*   **Containerization:** Docker
*   **API Testing:** Postman

## 📂 Project Structure

```text
OurAPI2026/
│
├── models/              # Database models (student.py, report.py)
├── resources/           # API endpoint logic
├── app.py               # Application entry point
├── db.py                # Database initialization and connection
├── schema.py            # Database schema definitions
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker build instructions
└── OurAPI.db            # SQLite database file
