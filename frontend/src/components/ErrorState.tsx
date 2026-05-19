export default function ErrorState({
  message,
  hint,
}: {
  message: string;
  hint?: string;
}) {
  return (
    <div className="rounded-xl border border-bear/40 bg-bear-soft/60 p-6 text-bear">
      <h3 className="text-base font-semibold">Couldn&apos;t load market data</h3>
      <p className="mt-1 text-sm">{message}</p>
      {hint ? <p className="mt-2 text-xs opacity-80">{hint}</p> : null}
    </div>
  );
}
