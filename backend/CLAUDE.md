# Backend — Django REST API

Django 5.2 + DRF 3.16. Single app: `vendors/`.

## Structure

```
backend/
├── config/
│   ├── settings.py     — Django settings (DATABASE_URL from env)
│   └── urls.py         — Root URL config; mounts vendors.urls at /api/
├── vendors/
│   ├── models.py       — Vendor, Technology, Requirement
│   ├── serializers.py  — DRF serializers
│   ├── views.py        — VendorViewSet, RequirementViewSet, score_vendors
│   ├── scoring.py      — Scoring logic (stub — replace this)
│   ├── urls.py         — Router + score endpoint
│   └── management/commands/seed_vendors.py
└── entrypoint.sh       — Waits for DB, migrates, seeds, starts runserver
```

## Running

```bash
# Start everything
docker compose up

# Shell into backend
docker compose exec backend bash

# Django management
docker compose exec backend python manage.py shell
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py seed_vendors
```

## Adding a Migration

```bash
docker compose exec backend python manage.py makemigrations
docker compose exec backend python manage.py migrate
```

## Scoring Service

`vendors/scoring.py` is the entry point for the scoring algorithm. It exports:

```python
def rank_vendors(vendors: QuerySet, weights: dict) -> list[dict]:
    # Returns list of dicts: {vendor, total_score, score_breakdown}
```

The `score_vendors` view in `views.py` calls this and serializes the result.

## Settings

All configuration comes from environment variables:
- `DATABASE_URL` — Postgres connection string
- `DJANGO_SECRET_KEY` — Django secret
- `DJANGO_DEBUG` — "True" or "False"

`CORS_ALLOW_ALL_ORIGINS = True` in DEBUG mode so the frontend can reach the API.
