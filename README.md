# 🎓 Student Management API

A simple REST API for managing student records, built with FastAPI. It handles student data with built-in validation and filtering.

## ✨ Features
- ➕ Create student profiles (name, email, grade, age)
- 📋 List all students with optional filters (`?grade=A&min_age=18`)
- 🔍 Retrieve a single student by ID
- ❌ Delete a student record
- ✅ Automatic validation for emails, age (5-100), and grades (A-F)

## 🛠️ Tech Stack
- **FastAPI** - Web framework
- **Pydantic** - Data validation & EmailStr
- **Uvicorn** - ASGI server

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/asundah/fastapi-student-api.git
cd fastapi-student-api
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Run the Server

```bash
uvicorn main:app --reload
```

3. Explore the API

Open http://localhost:8000/docs for the interactive Swagger UI.

📡 API Endpoints

Method Endpoint Description
POST /students Create a student
GET /students Get all students (with optional ?grade=A&min_age=18)
GET /students/{id} Get a student by ID
DELETE /students/{id} Delete a student

🧪 Example Request

POST /students

```json
{
  "name": "Bob",
  "email": "bob@student.com",
  "grade": "A",
  "age": 22
}
```

Response:

```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@student.com",
  "grade": "A",
  "age": 22,
  "created_at": "2024-06-28T10:00:00"
}
```

📄 License

MIT License

👨‍💻 Author

Amos Asunda
github: @asundah
