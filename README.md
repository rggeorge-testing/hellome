# Founding Engineer Exercise — Vendor Scoring

You have **90 minutes**. Time is intentionally compressed in this exercise to force you to prioritize and make tradeoffs.

## Setup

```bash
cp .env.example .env
docker compose up
```

- Frontend: http://localhost:5173
- API: http://localhost:8000/api/

First boot takes ~30 seconds while the backend migrates and seeds ~170 vendors. The page will show vendors once the backend is ready.

---

## Context

You're working on a defense-tech market intelligence tool. A program manager has an RFP for a counter-UAS system and wants to know which vendors best match. The database is pre-loaded with real C-UAS vendors, each scored across three dimensions:

- **Cost** (`cost_score`, 0–100) — lower means cheaper / better value
- **Speed** (`speed_score`, 0–100) — higher means faster delivery
- **Technical** (`technical_score`, 0–100) — higher means stronger technical capability

Some vendors are missing one or more scores — the data isn't always complete.

The current app shows a ranked list, but the scoring is a stub that doesn't actually rank anything. Your job is to make it real.

---

## What To Build


Your task is to make this market search tool more useful. The intended user is a program manager searching for counter-UAS products. We recommend a few main areas to focus on:
- The scoring algorithm that produces meaningful rankings
- UI inputs that allow the user to tweak their preferences iteratively
- An informative display that organizes results helpfully

The whole code base is yours to change. Documentation, too; make sure to **Update `CLAUDE.md`** with what you changed, why, and any new patterns you introduced.

---

## Tips

- Read `CLAUDE.md` and the existing code before touching anything
- Use whatever tools you normally use — AI coding assistants included
- We'll do a brief screen-share walkthrough at the end; talk through your thinking as you go

---

## Submission

Open a PR against your fork when you're done. Include a short description of what you built and what you'd do differently with more time.
