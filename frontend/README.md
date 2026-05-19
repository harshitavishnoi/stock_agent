# StockAI Frontend

Next.js 15 + React 19 + TypeScript + Tailwind CSS.

## Quick start (local)

```bash
cp .env.local.example .env.local
npm install
npm run dev
```

Open http://localhost:3000.

The landing page calls the backend at `NEXT_PUBLIC_API_URL` (default
`http://localhost:8000/api/v1`). Make sure the FastAPI backend is running:

```bash
# from repo root
cd ../backend
uvicorn main:app --reload
```

## Quick start (docker-compose)

```bash
# from repo root
docker-compose up -d
```

The frontend will be available at http://localhost:3000 and the backend at
http://localhost:8000.

## Project layout

```
frontend/
  src/
    app/                # Next.js App Router
      layout.tsx        # Root layout (fonts, globals)
      page.tsx          # Landing page (Market Overview)
      globals.css       # Tailwind directives + CSS vars
    components/
      MarketOverviewView.tsx
    lib/
      api.ts            # Server/client API helpers
    types/
      market.ts         # Types mirroring backend Pydantic schemas
  next.config.mjs
  tailwind.config.ts
  postcss.config.mjs
  tsconfig.json
  Dockerfile
```

## Scripts

| Command | Description |
| --- | --- |
| `npm run dev` | Start dev server with hot reload |
| `npm run build` | Production build |
| `npm run start` | Start production server (after `build`) |
| `npm run lint` | Lint with Next ESLint config |
| `npm run typecheck` | Run TypeScript compiler in no-emit mode |
