/**
 * TypeScript types mirroring the backend Pydantic schemas in
 * `backend/app/schemas/stock.py`.
 *
 * Keep these in sync with the backend; consider generating from OpenAPI
 * once the API stabilises (Phase 10).
 */

export interface MarketIndex {
  symbol: string;
  name: string;
  price: number;
  change: number;
  change_percent: number;
  volume?: number | null;
}

export interface MoverEntry {
  symbol: string;
  name: string;
  price: number;
  change_percent: number;
}

export interface MostActiveEntry {
  symbol: string;
  name: string;
  price: number;
  volume: number;
}

export type MarketStatus =
  | "open"
  | "closed"
  | "pre-market"
  | "after-hours"
  | "unknown";

export interface MarketOverview {
  indices: MarketIndex[];
  top_gainers: MoverEntry[];
  top_losers: MoverEntry[];
  most_active: MostActiveEntry[];
  market_status: MarketStatus;
  /** ISO 8601 timestamp from the backend */
  last_updated: string;
}
