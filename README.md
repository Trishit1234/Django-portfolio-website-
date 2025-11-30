# Django Portfolio Website

A GitHub-ready **Django full‑stack portfolio** project with:
- Projects & skills managed via Django Admin
- Public pages: Home, Projects, Project Detail, Contact (with email + admin inbox)
- Bootstrap-based templates
- SQLite by default; ready for production hardening

## Quickstart

```bash
# 1) Create and activate a virtualenv (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Initialize DB
python portfolio_site/manage.py migrate
python portfolio_site/manage.py createsuperuser

# 4) Run dev server
python portfolio_site/manage.py runserver
```

Open: http://127.0.0.1:8000

Admin: http://127.0.0.1:8000/admin

## Deploy tips
- Add your hostname to `ALLOWED_HOSTS` in `settings.py`
- Set `DEBUG = False`
- Configure static files collection: `python manage.py collectstatic`
- Consider `whitenoise` (already included) or a CDN for static
