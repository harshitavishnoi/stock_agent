import type {
  MarketIndex,
  MarketOverview,
  MostActiveEntry,
  MoverEntry,
} from "@/types/market";

const numberFmt = new Intl.NumberFormat("en-US", {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});

const compactFmt = new Intl.NumberFormat("en-US", {
  notation: "compact",
  maximumFractionDigits: 2,
});

function formatPrice(value: number): string {
  return numberFmt.format(value);
}

function formatPercent(value: number): string {
  const sign = value > 0 ? "+" : "";
  return `${sign}${numberFmt.format(value)}%`;
}

function formatChange(value: number): string {
  const sign = value > 0 ? "+" : "";
  return `${sign}${numberFmt.format(value)}`;
}

function changeClasses(value: number): string {
  if (value > 0) return "text-bull";
  if (value < 0) return "text-bear";
  return "text-slate-500";
}

function formatTimestamp(iso: string): string {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleString();
}

function StatusPill({ status }: { status: MarketOverview["market_status"] }) {
  const map: Record<MarketOverview["market_status"], string> = {
    open: "bg-bull-soft text-bull",
    closed: "bg-slate-100 text-slate-600",
    "pre-market": "bg-amber-100 text-amber-700",
    "after-hours": "bg-indigo-100 text-indigo-700",
    unknown: "bg-slate-100 text-slate-500",
  };
  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-medium uppercase tracking-wide ${map[status]}`}
    >
      <span className="h-1.5 w-1.5 rounded-full bg-current" />
      Market {status}
    </span>
  );
}

function IndexCard({ idx }: { idx: MarketIndex }) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm transition hover:shadow-md dark:border-slate-800 dark:bg-slate-900">
      <div className="flex items-baseline justify-between">
        <div>
          <div className="text-xs font-medium uppercase tracking-wide text-slate-500">
            {idx.symbol}
          </div>
          <div className="text-sm font-semibold text-slate-800 dark:text-slate-100">
            {idx.name}
          </div>
        </div>
        <div className={`text-xs font-medium ${changeClasses(idx.change)}`}>
          {formatPercent(idx.change_percent)}
        </div>
      </div>
      <div className="mt-3 flex items-baseline gap-2">
        <span className="font-tabular text-2xl font-semibold tracking-tight">
          {formatPrice(idx.price)}
        </span>
        <span className={`font-tabular text-sm ${changeClasses(idx.change)}`}>
          {formatChange(idx.change)}
        </span>
      </div>
    </div>
  );
}

function MoverRow({
  entry,
  variant,
}: {
  entry: MoverEntry;
  variant: "gainer" | "loser";
}) {
  return (
    <li className="flex items-center justify-between border-b border-slate-100 py-2.5 last:border-0 dark:border-slate-800">
      <div>
        <div className="text-sm font-semibold">{entry.symbol}</div>
        <div className="text-xs text-slate-500">{entry.name}</div>
      </div>
      <div className="text-right">
        <div className="font-tabular text-sm font-semibold">
          ${formatPrice(entry.price)}
        </div>
        <div
          className={`font-tabular text-xs ${
            variant === "gainer" ? "text-bull" : "text-bear"
          }`}
        >
          {formatPercent(entry.change_percent)}
        </div>
      </div>
    </li>
  );
}

function ActiveRow({ entry }: { entry: MostActiveEntry }) {
  return (
    <li className="flex items-center justify-between border-b border-slate-100 py-2.5 last:border-0 dark:border-slate-800">
      <div>
        <div className="text-sm font-semibold">{entry.symbol}</div>
        <div className="text-xs text-slate-500">{entry.name}</div>
      </div>
      <div className="text-right">
        <div className="font-tabular text-sm font-semibold">
          ${formatPrice(entry.price)}
        </div>
        <div className="font-tabular text-xs text-slate-500">
          Vol {compactFmt.format(entry.volume)}
        </div>
      </div>
    </li>
  );
}

function Panel({
  title,
  children,
  empty,
}: {
  title: string;
  children: React.ReactNode;
  empty?: boolean;
}) {
  return (
    <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-900">
      <h3 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
        {title}
      </h3>
      {empty ? (
        <p className="text-sm text-slate-400">No data yet — Phase 2.</p>
      ) : (
        <ul className="divide-y divide-slate-100 dark:divide-slate-800">
          {children}
        </ul>
      )}
    </section>
  );
}

export default function MarketOverviewView({ data }: { data: MarketOverview }) {
  return (
    <div className="space-y-8">
      <header className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-semibold tracking-tight">
            Market Overview
          </h2>
          <p className="mt-1 text-sm text-slate-500">
            Last updated {formatTimestamp(data.last_updated)}
          </p>
        </div>
        <StatusPill status={data.market_status} />
      </header>

      <section>
        <h3 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
          Global indices
        </h3>
        {data.indices.length === 0 ? (
          <p className="text-sm text-slate-400">No indices available.</p>
        ) : (
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5">
            {data.indices.map((idx) => (
              <IndexCard key={idx.symbol} idx={idx} />
            ))}
          </div>
        )}
      </section>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <Panel title="Top gainers" empty={data.top_gainers.length === 0}>
          {data.top_gainers.map((m) => (
            <MoverRow key={m.symbol} entry={m} variant="gainer" />
          ))}
        </Panel>
        <Panel title="Top losers" empty={data.top_losers.length === 0}>
          {data.top_losers.map((m) => (
            <MoverRow key={m.symbol} entry={m} variant="loser" />
          ))}
        </Panel>
        <Panel title="Most active" empty={data.most_active.length === 0}>
          {data.most_active.map((m) => (
            <ActiveRow key={m.symbol} entry={m} />
          ))}
        </Panel>
      </div>
    </div>
  );
}
