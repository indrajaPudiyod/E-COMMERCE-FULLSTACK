
## Quick Start (Local, SQLite)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_admin
python manage.py runserver 0.0.0.0:8000
```
Open: `http://localhost:8000/` → Admin Login UI  
Seed Admin: `admin@example.com / Admin@12345`

