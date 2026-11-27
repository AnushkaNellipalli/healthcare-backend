# Healthcare Backend API

A Django REST Framework backend with JWT authentication and PostgreSQL for managing patients, doctors, and patient-doctor mappings.

## Tech Stack
Python, Django, Django REST Framework, SimpleJWT, PostgreSQL

## Setup
1. Clone the repo and open the folder.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your values (SECRET_KEY, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT).
4. Create the database: `CREATE DATABASE healthcare_db;`
5. Run: `python manage.py migrate`
6. Start: `python manage.py runserver`

## API Endpoints

**Auth**
- POST `/api/auth/register/`
- POST `/api/auth/login/`

**Patients** (login required)
- POST, GET `/api/patients/`
- GET, PUT, DELETE `/api/patients/<id>/`

**Doctors** (login required)
- POST, GET `/api/doctors/`
- GET, PUT, DELETE `/api/doctors/<id>/`

**Mappings** (login required)
- POST, GET `/api/mappings/`
- GET `/api/mappings/<patient_id>/`
- DELETE `/api/mappings/<id>/`

## Authentication
Log in to get a token, then send it in the header:
`Authorization: Bearer <access_token>`

## Testing
Import `Healthcare_API.postman_collection.json` into Postman.

## Author
Anushka Nellipalli
