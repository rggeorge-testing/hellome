# Frontend — React + Vite

React 18, TypeScript 5.3, Vite 5, Tailwind CSS 3.4.

## Structure

```
frontend/src/
├── main.tsx              — Entry point
├── App.tsx               — Root layout
├── api.ts                — Fetch wrapper + TypeScript types
├── index.css             — Tailwind base imports
└── components/
    └── MarketView.tsx    — Main vendor ranking table
```

## Running

Vite dev server starts automatically via `docker compose up`. Hot reload is enabled; changes to `src/` appear immediately.

If running outside Docker:
```bash
cd frontend
npm install
npm run dev
```

## API Client

`src/api.ts` exports typed fetch functions. All requests go to `http://localhost:8000`.

```typescript
import { fetchRankedVendors } from "../api";

const results = await fetchRankedVendors({
  cost: 0.33,
  speed: 0.33,
  technical: 0.34,
});
```

## Styling

Tailwind utility classes only — no component library. Keep it functional; don't over-style.

## TypeScript

Key types (defined in `api.ts`):
- `Vendor` — vendor record with nullable score fields
- `ScoredVendor` — vendor + total_score + score_breakdown
- `Weights` — `{ cost, speed, technical }` all numbers
