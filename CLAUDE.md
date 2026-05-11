# Vendor Scoring — Coding Exercise

A defense-tech market intelligence tool. Users have an RFP for a counter-UAS system and want to see which vendors best match. The app loads ~170 real C-UAS vendors and ranks them against weighted scoring dimensions.

**Update this file when you change architecture, add new patterns, or introduce new conventions.**

---

## Architecture

```
docker-compose.yml
├── db          — Postgres 15 (port 5432)
├── backend     — Django 5.2 REST API (port 8000)
└── frontend    — React + Vite dev server (port 5173)
```

No auth. All API endpoints are open.

---

## Running

```bash
cp .env.example .env
docker compose up
```

- Frontend: http://localhost:5173
- API: http://localhost:8000/api/
- Django admin: http://localhost:8000/admin/

The entrypoint auto-runs migrations and seeds data on first boot.

To re-seed from scratch:

```bash
docker compose exec backend python manage.py flush --noinput
docker compose exec backend python manage.py seed_vendors
```

---

## Data Model

**Vendor** — a defense company with three scored dimensions:
- `cost_score` (0–100): lower = cheaper / better value
- `speed_score` (0–100): higher = faster delivery
- `technical_score` (0–100): higher = stronger technical capability
- Some vendors have null scores (data not available)

**Technology** — C-UAS capability category (e.g. "C-UAS Radar Systems", "Non-Kinetic C-UAS Defeat")

**Requirement** — one line from the RFP, with importance (1–5, default 3) and a hard-stop flag (`hard_requirement`)

---

## Key Files

| File | Purpose |
|------|---------|
| `backend/vendors/models.py` | Vendor, Technology, Requirement models |
| `backend/vendors/scoring.py` | Scoring logic — **start here** |
| `backend/vendors/views.py` | API views including `POST /api/score/` |
| `backend/vendors/serializers.py` | DRF serializers |
| `backend/vendors/management/commands/seed_vendors.py` | Loads vendor data |
| `frontend/src/api.ts` | API client |
| `frontend/src/components/MarketView.tsx` | Main UI component |

---

## API

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/vendors/` | All vendors with technologies |
| GET | `/api/vendors/<id>/` | Single vendor detail |
| GET | `/api/requirements/` | RFP requirements |
| POST | `/api/score/` | Rank vendors by weighted score |

`POST /api/score/` body:
```json
{
  "weights": {
    "cost": 0.33,
    "speed": 0.33,
    "technical": 0.34
  }
}
```

---

## Conventions

- UUID primary keys on all models
- API responses are JSON; no authentication required
- Frontend uses functional React components with hooks
- No TypeScript `any` — keep types explicit
- Backend uses Django REST Framework `ModelViewSet` for CRUD; plain `@api_view` for custom logic
