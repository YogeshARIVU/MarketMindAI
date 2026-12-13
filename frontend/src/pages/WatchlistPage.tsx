
import { ArrowLeft, Plus, Star } from "lucide-react";
import { Link } from "react-router-dom";
import { ROUTES } from "../config/routes";

const companies = [
  { name: "Reliance Industries", symbol: "RELIANCE.NS", sector: "Energy" },
  { name: "Tata Consultancy Services", symbol: "TCS.NS", sector: "Technology" },
  { name: "Infosys", symbol: "INFY.NS", sector: "IT Services" },
];

export default function WatchlistPage() {
  return (
    <main className="min-h-screen bg-navy-950 px-6 py-10 text-ivory">
      <div className="mx-auto max-w-6xl">
        <Link to={ROUTES.dashboard} className="inline-flex items-center gap-2 text-sm text-muted hover:text-sandal-300">
          <ArrowLeft size={16} /> Dashboard
        </Link>

        <div className="mt-10 flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm font-semibold tracking-widest text-sandal-300">YOUR PORTFOLIO RESEARCH</p>
            <h1 className="mt-3 text-3xl font-bold">Company Watchlist</h1>
            <p className="mt-2 text-muted">Keep your preferred companies together for easier research.</p>
          </div>

          <button className="inline-flex items-center gap-2 rounded-xl bg-sandal-500 px-5 py-3 font-semibold text-white hover:bg-sandal-400">
            <Plus size={18} /> Add Company
          </button>
        </div>

        <div className="mt-10 space-y-4">
          {companies.map((company) => (
            <article key={company.symbol} className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-white/10 bg-navy-900 p-6">
              <div className="flex items-center gap-4">
                <div className="rounded-xl bg-sandal-500/15 p-3 text-sandal-300">
                  <Star size={21} />
                </div>
                <div>
                  <h2 className="font-semibold">{company.name}</h2>
                  <p className="mt-1 text-sm text-muted">{company.symbol} · {company.sector}</p>
                </div>
              </div>
              <span className="rounded-full border border-sandal-300/20 px-3 py-1 text-xs text-sandal-300">
                Sample company
              </span>
            </article>
          ))}
        </div>

        <p className="mt-6 text-xs text-muted">
          Sample watchlist data. Persistent watchlists will require backend storage.
        </p>
      </div>
    </main>
  );
}
