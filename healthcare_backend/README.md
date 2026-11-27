# Healthcare Backend (Django + DRF + PostgreSQL + JWT)

## Setup
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Windows: copy .env.example .env   (a .env is already included)
python manage.py migrate        # uses SQLite by default - nothing to install
# For PostgreSQL: set DB_ENGINE=postgres and the DB_* values in .env
python manage.py runserver
```
Run tests: `python manage.py test`

## Endpoints
| Method | URL | Auth | Description |
|---|---|---|---|
| POST | /api/auth/register/ | No | name, email, password |
| POST | /api/auth/login/ | No | returns `access` + `refresh` JWT |
| POST | /api/auth/token/refresh/ | No | refresh the access token |
| POST/GET | /api/patients/ | Yes | create / list **own** patients |
| GET/PUT/DELETE | /api/patients/<id>/ | Yes | own patient only (others -> 404) |
| POST/GET | /api/doctors/ | Yes | create / list all doctors |
| GET/PUT/DELETE | /api/doctors/<id>/ | Yes | anyone reads; only creator edits/deletes |
| POST/GET | /api/mappings/ | Yes | assign doctor to own patient / list mappings of own patients |
| GET | /api/mappings/<patient_id>/ | Yes | doctors assigned to that patient |
| DELETE | /api/mappings/<id>/ | Yes | remove a mapping |

Send the token as `Authorization: Bearer <access>`.

## Design notes
- Custom `User` model with email login (`accounts`).
- Ownership enforced in querysets, so other users' patients return 404 (no data leak).
- Unique constraint on (patient, doctor) prevents duplicate assignments.
- Uniform error format: `{"success": false, "errors": {...}}`.
- Secrets/DB config come from `.env` (never committed).
