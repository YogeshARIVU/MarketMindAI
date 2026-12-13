
import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  ArrowRight,
  BrainCircuit,
  ChartNoAxesCombined,
  Clock3,
  FileText,
  Search,
  Settings,
  Star,
  TrendingUp,
  Mail,
  LoaderCircle,
  CheckCircle2,
  AlertCircle,
  LogOut,
} from "lucide-react";

import { ROUTES } from "../config/routes";
import { logoutUser } from "../services/authService";
import { runCompanyResearch } from "../services/researchService";
import { sendResearchReport } from "../services/notificationService";
import type { ResearchResponse, AgentResult } from "../types/research";

const watchlist = [
  { name: "Reliance Industries", symbol: "RELIANCE.NS", sector: "Energy" },
  { name: "Tata Consultancy Services", symbol: "TCS.NS", sector: "Technology" },
  { name: "Infosys", symbol: "INFY.NS", sector: "IT Services" },
];

const overviewCards = [
  {
    label: "Companies tracked",
    value: "03",
    detail: "Sample watchlist",
    icon: Star,
  },
  {
    label: "Research reports",
    value: "03",
    detail: "Sample report history",
    icon: FileText,
  },
  {
    label: "Research framework",
    value: "09",
    detail: "Specialist AI agents",
    icon: BrainCircuit,
  },
  {
    label: "Research status",
    value: "Ready",
    detail: "Submit a company to begin",
    icon: TrendingUp,
  },
];

function getAgentName(agent: AgentResult): string {
  return typeof agent.agent_name === "string"
    ? agent.agent_name.replace("Agent", " Agent")
    : "Research Agent";
}

function getAgentStatus(agent: AgentResult): string {
  return typeof agent.status === "string" ? agent.status : "unknown";
}

function getAgentSummary(agent: AgentResult): string {
  return typeof agent.summary === "string" ? agent.summary : "";
}

function getAgentFindings(agent: AgentResult): string[] {
  return Array.isArray(agent.findings)
    ? agent.findings.filter(
        (item): item is string => typeof item === "string"
      )
    : [];
}

function formatMetric(value: unknown): string {
  if (typeof value === "number") {
    return Number.isFinite(value)
      ? value.toLocaleString("en-IN", { maximumFractionDigits: 2 })
      : "N/A";
  }

  if (typeof value === "string") return value;
  if (typeof value === "boolean") return value ? "Yes" : "No";

  return "N/A";
}

export default function DashboardPage() {
  const navigate = useNavigate();

  const [symbol, setSymbol] = useState("");
  const [email, setEmail] = useState("");
  const [research, setResearch] = useState<ResearchResponse | null>(null);

  const [loading, setLoading] = useState(false);
  const [emailLoading, setEmailLoading] = useState(false);

  const [error, setError] = useState("");
  const [emailMessage, setEmailMessage] = useState("");

  function handleLogout() {
    logoutUser();
    navigate(ROUTES.login, { replace: true });
  }

  async function handleResearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!symbol.trim()) {
      setError("Please enter a valid stock symbol.");
      return;
    }

    setLoading(true);
    setError("");
    setEmailMessage("");
    setResearch(null);

    try {
      const result = await runCompanyResearch(symbol);
      setResearch(result);
      setSymbol(result.symbol);
    } catch (err: unknown) {
      const message =
        typeof err === "object" &&
        err !== null &&
        "response" in err &&
        typeof err.response === "object" &&
        err.response !== null &&
        "data" in err.response &&
        typeof err.response.data === "object" &&
        err.response.data !== null &&
        "detail" in err.response.data &&
        typeof err.response.data.detail === "string"
          ? err.response.data.detail
          : "Research failed. Please check that your backend is running.";

      setError(message);
    } finally {
      setLoading(false);
    }
  }

  async function handleEmailReport(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!research) return;

    if (!email.trim()) {
      setEmailMessage("Please enter your email address.");
      return;
    }

    setEmailLoading(true);
    setEmailMessage("");

    try {
      await sendResearchReport(research.symbol, email);
      setEmailMessage(
        "Research report sent successfully. Please check your inbox."
      );
    } catch {
      setEmailMessage(
        "Email delivery failed. Please check your email address and backend logs."
      );
    } finally {
      setEmailLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-navy-950 text-ivory">
      <header className="sticky top-0 z-40 border-b border-white/10 bg-navy-950/95 backdrop-blur-xl">
        <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <Link to={ROUTES.home} className="text-xl font-bold">
            MarketMind<span className="text-sandal-400"> AI.</span>
          </Link>

          <div className="hidden items-center gap-7 text-sm text-muted md:flex">
            <span className="font-semibold text-sandal-300">Dashboard</span>
            <Link to={ROUTES.watchlist} className="transition hover:text-ivory">
              Watchlist
            </Link>
            <Link to={ROUTES.settings} className="transition hover:text-ivory">
              Settings
            </Link>
          </div>

          <div className="flex items-center gap-3">
            <Link
              to={ROUTES.settings}
              aria-label="Settings"
              className="rounded-xl border border-white/10 p-2.5 text-muted hover:text-sandal-300"
            >
              <Settings size={19} />
            </Link>

            <button
              type="button"
              onClick={handleLogout}
              className="inline-flex items-center gap-2 rounded-xl border border-white/10 px-4 py-2.5 text-sm text-muted transition hover:border-red-400/40 hover:text-red-300"
            >
              <LogOut size={17} />
              Logout
            </button>
          </div>
        </nav>
      </header>

      <main className="mx-auto max-w-7xl px-6 py-10">
        <section className="flex flex-wrap items-start justify-between gap-5">
          <div>
            <p className="text-sm font-semibold tracking-[0.18em] text-sandal-300">
              FINANCIAL RESEARCH WORKSPACE
            </p>

            <h1 className="mt-3 text-3xl font-bold md:text-4xl">
              Welcome to MarketMind AI
            </h1>

            <p className="mt-3 max-w-2xl leading-7 text-muted">
              Your research workspace for understanding companies, financial
              performance, market trends and potential risks.
            </p>
          </div>

          <div className="flex items-center gap-2 rounded-xl border border-white/10 bg-navy-900 px-4 py-3 text-sm text-muted">
            <Clock3 size={17} className="text-sandal-300" />
            Your research workspace
          </div>
        </section>

        {/* Research form */}
        <section className="mt-10 overflow-hidden rounded-3xl border border-sandal-300/20 bg-gradient-to-br from-navy-900 to-navy-800 p-7 md:p-10">
          <div className="grid gap-8 md:grid-cols-[1.4fr_0.6fr] md:items-center">
            <div>
              <div className="flex items-center gap-2 text-sandal-300">
                <BrainCircuit size={21} />
                <span className="text-sm font-semibold tracking-widest">
                  AI COMPANY RESEARCH
                </span>
              </div>

              <h2 className="mt-5 text-2xl font-bold md:text-3xl">
                What company would you like to research?
              </h2>

              <p className="mt-3 max-w-xl leading-7 text-muted">
                Analyze company fundamentals, technical indicators, financial
                news and research risks using your nine-agent system.
              </p>

              <form
                onSubmit={handleResearch}
                className="mt-7 flex flex-col gap-3 sm:flex-row"
              >
                <div className="flex flex-1 items-center gap-3 rounded-xl border border-white/10 bg-navy-950 px-4">
                  <Search size={19} className="shrink-0 text-muted" />

                  <input
                    value={symbol}
                    onChange={(event) => setSymbol(event.target.value)}
                    placeholder="Enter stock symbol (e.g. TCS.NS)"
                    className="min-w-0 flex-1 bg-transparent py-4 text-sm text-ivory outline-none placeholder:text-muted"
                    disabled={loading}
                  />
                </div>

                <button
                  type="submit"
                  disabled={loading}
                  className="inline-flex items-center justify-center gap-2 rounded-xl bg-sandal-500 px-6 py-4 font-semibold text-white transition hover:bg-sandal-400 disabled:cursor-not-allowed disabled:opacity-60"
                >
                  {loading ? (
                    <>
                      <LoaderCircle size={18} className="animate-spin" />
                      Researching...
                    </>
                  ) : (
                    <>
                      Research Company <ArrowRight size={18} />
                    </>
                  )}
                </button>
              </form>

              {error && (
                <p className="mt-4 flex items-center gap-2 text-sm text-red-300">
                  <AlertCircle size={17} />
                  {error}
                </p>
              )}

              <p className="mt-4 text-xs text-muted">
                Examples: RELIANCE.NS · TCS.NS · INFY.NS
              </p>
            </div>

            <div className="hidden justify-center md:flex">
              <div className="flex h-44 w-44 items-center justify-center rounded-full border border-sandal-300/20 bg-sandal-500/10">
                <div className="flex h-32 w-32 items-center justify-center rounded-full border border-sandal-300/30 bg-navy-950">
                  <ChartNoAxesCombined
                    size={58}
                    strokeWidth={1.3}
                    className="text-sandal-300"
                  />
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Overview */}
        <section className="mt-12">
          <div className="mb-6">
            <h2 className="text-xl font-bold">Research overview</h2>
            <p className="mt-2 text-sm text-muted">
              A snapshot of your research workspace.
            </p>
          </div>

          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
            {overviewCards.map((card) => {
              const Icon = card.icon;

              return (
                <article
                  key={card.label}
                  className="rounded-2xl border border-white/10 bg-navy-900 p-6"
                >
                  <div className="flex items-center justify-between">
                    <p className="text-sm text-muted">{card.label}</p>
                    <Icon size={20} className="text-sandal-300" />
                  </div>

                  <h3 className="mt-5 text-3xl font-bold">{card.value}</h3>
                  <p className="mt-2 text-xs text-muted">{card.detail}</p>
                </article>
              );
            })}
          </div>
        </section>

        {/* Live research results */}
        {research && (
          <section className="mt-12 space-y-7">
            <div className="rounded-2xl border border-sandal-300/20 bg-navy-900 p-6 md:p-8">
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <p className="text-sm font-semibold tracking-widest text-sandal-300">
                    COMPLETED COMPANY RESEARCH
                  </p>
                  <h2 className="mt-3 text-2xl font-bold">
                    {research.company_name || research.symbol}
                  </h2>
                  <p className="mt-1 text-sm text-muted">{research.symbol}</p>
                </div>

                <span className="rounded-full border border-sandal-300/30 bg-sandal-500/15 px-4 py-2 text-sm font-semibold text-sandal-300">
                  {research.research_outlook}
                </span>
              </div>

              <div className="mt-7 grid grid-cols-2 gap-4 md:grid-cols-4">
                {[
                  ["Total agents", research.total_agents],
                  ["Successful", research.successful_agents],
                  ["Insufficient data", research.insufficient_data_agents],
                  ["Failed", research.failed_agents],
                ].map(([label, value]) => (
                  <div
                    key={String(label)}
                    className="rounded-xl border border-white/10 bg-navy-950 p-4"
                  >
                    <p className="text-2xl font-bold">{value}</p>
                    <p className="mt-1 text-xs text-muted">{label}</p>
                  </div>
                ))}
              </div>
            </div>

            <div>
              <h2 className="mb-5 text-xl font-bold">
                Specialist agent findings
              </h2>

              <div className="grid gap-4 md:grid-cols-2">
                {research.agent_results.map((agent, index) => {
                  const metrics =
                    agent.metrics &&
                    typeof agent.metrics === "object" &&
                    !Array.isArray(agent.metrics)
                      ? Object.entries(
                          agent.metrics as Record<string, unknown>
                        )
                      : [];

                  return (
                    <article
                      key={`${getAgentName(agent)}-${index}`}
                      className="rounded-2xl border border-white/10 bg-navy-900 p-6"
                    >
                      <div className="flex items-center justify-between gap-3">
                        <h3 className="font-semibold">
                          {getAgentName(agent)}
                        </h3>

                        <span className="rounded-full border border-white/10 px-3 py-1 text-xs text-sandal-300">
                          {getAgentStatus(agent)}
                        </span>
                      </div>

                      <p className="mt-4 text-sm leading-7 text-muted">
                        {getAgentSummary(agent) ||
                          "No summary was provided by this agent."}
                      </p>

                      {getAgentFindings(agent).length > 0 && (
                        <div className="mt-4 space-y-2">
                          {getAgentFindings(agent).map((finding, i) => (
                            <p
                              key={i}
                              className="text-sm leading-6 text-ivory/80"
                            >
                              • {finding}
                            </p>
                          ))}
                        </div>
                      )}

                      {metrics.length > 0 && (
                        <div className="mt-5 border-t border-white/10 pt-4">
                          <p className="mb-3 text-xs font-semibold tracking-wider text-sandal-300">
                            KEY METRICS
                          </p>

                          <div className="grid grid-cols-2 gap-3">
                            {metrics.slice(0, 8).map(([key, value]) => (
                              <div key={key}>
                                <p className="text-xs text-muted">
                                  {key.replaceAll("_", " ")}
                                </p>
                                <p className="mt-1 text-sm font-semibold">
                                  {formatMetric(value)}
                                </p>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}
                    </article>
                  );
                })}
              </div>
            </div>

            {research.warnings.length > 0 && (
              <div className="rounded-xl border border-yellow-500/20 bg-yellow-500/5 p-5">
                <h3 className="font-semibold text-yellow-200">
                  Research warnings
                </h3>
                {research.warnings.map((warning, index) => (
                  <p key={index} className="mt-2 text-sm text-muted">
                    {warning}
                  </p>
                ))}
              </div>
            )}

            {/* Email report */}
            <div className="rounded-2xl border border-sandal-300/20 bg-navy-900 p-6 md:p-8">
              <div className="flex items-center gap-3">
                <Mail className="text-sandal-300" size={24} />
                <div>
                  <h2 className="text-xl font-bold">
                    Email your research report
                  </h2>
                  <p className="mt-1 text-sm text-muted">
                    Receive the generated report in your inbox.
                  </p>
                </div>
              </div>

              <form
                onSubmit={handleEmailReport}
                className="mt-6 flex flex-col gap-3 sm:flex-row"
              >
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(event) => setEmail(event.target.value)}
                  placeholder="Enter recipient email address"
                  className="min-w-0 flex-1 rounded-xl border border-white/10 bg-navy-950 px-4 py-4 text-sm text-ivory outline-none placeholder:text-muted focus:border-sandal-300"
                />

                <button
                  type="submit"
                  disabled={emailLoading}
                  className="inline-flex items-center justify-center gap-2 rounded-xl bg-sandal-500 px-6 py-4 font-semibold text-white transition hover:bg-sandal-400 disabled:opacity-60"
                >
                  {emailLoading ? (
                    <>
                      <LoaderCircle size={18} className="animate-spin" />
                      Sending...
                    </>
                  ) : (
                    <>
                      Send Report <ArrowRight size={18} />
                    </>
                  )}
                </button>
              </form>

              {emailMessage && (
                <p className="mt-4 flex items-center gap-2 text-sm text-sandal-300">
                  <CheckCircle2 size={17} />
                  {emailMessage}
                </p>
              )}

              <p className="mt-4 text-xs leading-6 text-muted">
                The email endpoint currently runs company research again before
                generating and sending the report.
              </p>
            </div>
          </section>
        )}

        {/* Watchlist and framework */}
        <section className="mt-12 grid gap-7 lg:grid-cols-2">
          <div className="rounded-2xl border border-white/10 bg-navy-900 p-6">
            <div className="flex items-center justify-between gap-3">
              <div>
                <h2 className="text-xl font-bold">Your watchlist</h2>
                <p className="mt-1 text-sm text-muted">
                  Sample companies selected for research
                </p>
              </div>

              <Link
                to={ROUTES.watchlist}
                className="inline-flex items-center gap-1 text-sm font-semibold text-sandal-300 hover:text-sandal-400"
              >
                View all <ArrowRight size={16} />
              </Link>
            </div>

            <div className="mt-6 space-y-3">
              {watchlist.map((company) => (
                <button
                  key={company.symbol}
                  type="button"
                  onClick={() => {
                    setSymbol(company.symbol);
                    window.scrollTo({ top: 0, behavior: "smooth" });
                  }}
                  className="flex w-full items-center justify-between gap-3 rounded-xl border border-white/10 bg-navy-950/70 p-4 text-left transition hover:border-sandal-300/40"
                >
                  <div className="flex items-center gap-3">
                    <div className="rounded-lg bg-sandal-500/15 p-2.5 text-sandal-300">
                      <Star size={17} />
                    </div>

                    <div>
                      <p className="text-sm font-semibold">{company.name}</p>
                      <p className="mt-1 text-xs text-muted">
                        {company.symbol} · {company.sector}
                      </p>
                    </div>
                  </div>

                  <ArrowRight size={17} className="text-muted" />
                </button>
              ))}
            </div>
          </div>

          <div className="rounded-2xl border border-white/10 bg-navy-900 p-6">
            <div className="flex items-center gap-3">
              <BrainCircuit className="text-sandal-300" size={24} />
              <div>
                <h2 className="text-xl font-bold">
                  Your AI research framework
                </h2>
                <p className="mt-1 text-sm text-muted">
                  Multiple specialist agents contribute to research.
                </p>
              </div>
            </div>

            <div className="mt-7 grid gap-4 sm:grid-cols-2">
              {[
                "Fundamental analysis",
                "Technical analysis",
                "News intelligence",
                "Risk assessment",
              ].map((item) => (
                <div
                  key={item}
                  className="flex items-center gap-3 rounded-xl border border-white/10 bg-navy-950 p-4"
                >
                  <TrendingUp size={18} className="text-sandal-300" />
                  <span className="text-sm font-medium">{item}</span>
                </div>
              ))}
            </div>

            <p className="mt-5 text-xs text-muted">
              Watchlist and report history are currently sample frontend data.
            </p>
          </div>
        </section>

        <footer className="mt-12 flex flex-wrap items-center justify-between gap-4 border-t border-white/10 py-7">
          <p className="text-sm font-semibold">
            MarketMind<span className="text-sandal-400"> AI.</span>
          </p>

          <div className="flex items-center gap-5 text-sm text-muted">
            <Link to={ROUTES.watchlist} className="hover:text-sandal-300">
              Watchlist
            </Link>
            <Link to={ROUTES.settings} className="hover:text-sandal-300">
              Settings
            </Link>
          </div>

          <p className="text-xs text-muted">
            Research smarter. Decide independently.
          </p>
        </footer>
      </main>
    </div>
  );
}

