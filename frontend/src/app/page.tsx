import ErrorState from "@/components/ErrorState";
import MarketOverviewView from "@/components/MarketOverviewView";
import { ApiError, fetchMarketOverview } from "@/lib/api";
import type { MarketOverview } from "@/types/market";

// Always re-fetch on each request — this is a live dashboard.
export const dynamic = "force-dynamic";

async function loadOverview(): Promise<
  | { ok: true; data: MarketOverview }
  | { ok: false; message: string; hint?: string }
> {
  try {
    const data = await fetchMarketOverview();
    return { ok: true, data };
  } catch (err) {
    if (err instanceof ApiError) {
      return {
        ok: false,
        message: `${err.message} (${err.url})`,
        hint:
          err.status === 0
            ? "Is the backend running on http://localhost:8000? Try `uvicorn main:app --reload` from the backend/ directory, or `docker-compose up backend`."
            : "Check the backend logs for details.",
      };
    }
    return {
      ok: false,
      message: err instanceof Error ? err.message : "Unknown error",
    };
  }
}

export default async function HomePage() {
  const result = await loadOverview();

  return (
    <main className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
      <section className="mb-10">
        <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-brand-600">
          <span className="h-2 w-2 rounded-full bg-brand-500" />
          StockAI · Phase 1 preview
        </div>
        <h1 className="mt-3 text-4xl font-bold tracking-tight sm:text-5xl">
          AI-powered market predictions
        </h1>
        <p className="mt-4 max-w-2xl text-lg text-slate-600 dark:text-slate-400">
          Real-time data, ML-driven forecasts, and explainable recommendations
          across global markets. This page is a live preview hitting{" "}
          <code className="rounded bg-slate-100 px-1.5 py-0.5 font-mono text-sm dark:bg-slate-800">
            GET /api/v1/market/overview
          </code>
          .
        </p>
      </section>

      {result.ok ? (
        <MarketOverviewView data={result.data} />
      ) : (
        <ErrorState message={result.message} hint={result.hint} />
      )}

      <footer className="mt-16 border-t border-slate-200 pt-6 text-xs text-slate-500 dark:border-slate-800">
        <p>
          Backend:{" "}
          <code className="font-mono">
            {process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1"}
          </code>
        </p>
        <p className="mt-1">Phase 1 — Project Foundation &amp; Architecture.</p>
      </footer>
    </main>
  );
}
