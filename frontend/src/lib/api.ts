/**
 * Thin API client for the StockAI backend.
 *
 * Resolution order for the base URL:
 *   1. INTERNAL_API_URL          (server-only, e.g. `http://backend:8000/api/v1`
 *                                 inside docker-compose)
 *   2. NEXT_PUBLIC_API_URL       (works on both server and client)
 *   3. http://localhost:8000/api/v1
 */

import type { MarketOverview } from "@/types/market";

function getBaseUrl(): string {
  if (typeof window === "undefined") {
    // Server-side: prefer the internal docker hostname when available
    return (
      process.env.INTERNAL_API_URL ??
      process.env.NEXT_PUBLIC_API_URL ??
      "http://localhost:8000/api/v1"
    );
  }
  // Client-side: must use the publicly reachable URL
  return process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";
}

export class ApiError extends Error {
  status: number;
  url: string;

  constructor(message: string, status: number, url: string) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.url = url;
  }
}

interface FetchOptions {
  /**
   * Cache strategy. Defaults to `no-store` so the landing page always reflects
   * the latest backend state during early development.
   */
  cache?: RequestCache;
  /** Optional revalidate window (seconds) when `cache` is not `no-store`. */
  revalidate?: number;
  signal?: AbortSignal;
}

async function apiFetch<T>(path: string, opts: FetchOptions = {}): Promise<T> {
  const base = getBaseUrl();
  const url = `${base}${path}`;
  const { cache = "no-store", revalidate, signal } = opts;

  const init: RequestInit & { next?: { revalidate?: number } } = {
    headers: { Accept: "application/json" },
    signal,
  };

  if (cache === "no-store") {
    init.cache = "no-store";
  } else if (revalidate !== undefined) {
    init.next = { revalidate };
  } else {
    init.cache = cache;
  }

  let res: Response;
  try {
    res = await fetch(url, init);
  } catch (err) {
    const reason = err instanceof Error ? err.message : "unknown error";
    throw new ApiError(`Network error contacting ${url}: ${reason}`, 0, url);
  }

  if (!res.ok) {
    throw new ApiError(
      `Request failed with status ${res.status}`,
      res.status,
      url,
    );
  }

  return (await res.json()) as T;
}

/** GET /market/overview */
export function fetchMarketOverview(
  opts?: FetchOptions,
): Promise<MarketOverview> {
  return apiFetch<MarketOverview>("/market/overview", opts);
}
