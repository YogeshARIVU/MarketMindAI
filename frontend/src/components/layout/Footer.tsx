
export default function Footer() {
  return (
    <footer className="border-t border-white/10 bg-navy-950 px-6 py-8">
      <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-4 md:flex-row">

        <p className="text-lg font-bold">
          MarketMind
          <span className="text-sandal-400"> AI.</span>
        </p>

        <p className="text-sm text-muted">
          Research smarter. Decide independently.
        </p>

        <p className="text-xs text-muted">
          © 2026 MarketMind AI
        </p>

      </div>
    </footer>
  );
}
