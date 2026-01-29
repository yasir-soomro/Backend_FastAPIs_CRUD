# FastAPI Course - Student Management System

This project is a simple Student Management API built with FastAPI as part of a FastAPI course. It demonstrates basic CRUD (Create, Read, Update, Delete) operations using FastAPI and Pydantic models.

## Features

- Add new students with unique IDs
- Retrieve all students
- Retrieve a specific student by ID
- Update student information
- Delete students
- Data validation using Pydantic models

## Technologies Used

- [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework for building APIs with Python
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation and settings management using Python type hints
- UUID - For generating unique student IDs

## Project Structure

- `main.py` - Contains the FastAPI application with all CRUD endpoints
- `pyproject.toml` - Project configuration and dependencies
- `README.md` - This file

## API Endpoints

### POST `/add-student`
Adds a new student to the database.

Request body:
```json
{
  "name": "John Doe",
  "age": 20,
  "email": "john.doe@example.com",
  "grade": "A"
}
```

Response:
```json
{
  "message": "Student added successfully",
  "student": {
    "id": "uuid-string",
    "name": "John Doe",
    "age": 20,
    "email": "john.doe@example.com",
    "grade": "A"
  }
}
```

### GET `/students`
Retrieves all students in the database.

Response:
```json
[
  {
    "id": "uuid-string",
    "name": "John Doe",
    "age": 20,
    "email": "john.doe@example.com",
    "grade": "A"
  }
]
```

### GET `/students/{student_id}`
Retrieves a specific student by their ID.

Response:
```json
{
  "id": "uuid-string",
  "name": "John Doe",
  "age": 20,
  "email": "john.doe@example.com",
  "grade": "A"
}
```

### PUT `/students/{student_id}`
Updates a specific student's information.

Request body:
```json
{
  "name": "Updated Name",
  "age": 21,
  "email": "updated.email@example.com",
  "grade": "B"
}
```

Response:
```json
{
  "message": "Student updated successfully",
  "student": {
    "id": "uuid-string",
    "name": "Updated Name",
    "age": 21,
    "email": "updated.email@example.com",
    "grade": "B"
  }
}
```

### DELETE `/students/{student_id}`
Deletes a specific student by their ID.

Response:
```json
{
  "message": "Student deleted successfully"
}
```

## Setup Instructions

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
4. Install dependencies:
   ```bash
   pip install fastapi uvicorn
   ```
5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`.

## How to Use

Once the application is running, you can interact with the API using tools like curl, Postman, or directly through the FastAPI automatic documentation at `http://localhost:8000/docs`.

## Data Model

Students have the following properties:
- `id`: Unique identifier (UUID string)
- `name`: Student's name (string)
- `age`: Student's age (integer)
- `email`: Student's email address (string)
- `grade`: Student's grade (string or integer)

## Notes

- The application stores data in memory using a Python list, so data will be lost when the server restarts
- All student IDs are automatically generated using UUID4
- The application includes automatic request validation using Pydantic models