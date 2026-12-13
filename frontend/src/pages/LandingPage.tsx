
import {
  ArrowRight,
  BrainCircuit,
  ChartNoAxesCombined,
  Mail,
  ShieldCheck,
  TrendingUp,
} from "lucide-react";

import Navbar from "../components/layout/Navbar";
import Footer from "../components/layout/Footer";
import Button from "../components/ui/Button";
import SectionHeading from "../components/common/SectionHeading";
import FeatureCard from "../components/common/FeatureCard";
import { landingContent } from "../data/landing";
import { ROUTES } from "../config/routes";

const featureIcons = {
  financial: "↗",
  agents: "✳",
  reports: "✉",
};

const researchSteps = [
  {
    number: "01",
    title: "Choose a company",
    description:
      "Enter a company name or stock symbol to begin a research request.",
  },
  {
    number: "02",
    title: "AI performs research",
    description:
      "Specialist agents examine available financial data, technical indicators, news and risks.",
  },
  {
    number: "03",
    title: "Receive your report",
    description:
      "Review a structured research report and receive it directly in your inbox.",
  },
];

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-navy-950 text-ivory">
      <Navbar />

      <main>
        <section className="relative overflow-hidden">
          <div className="pointer-events-none absolute -right-40 -top-32 h-[480px] w-[480px] rounded-full bg-sandal-500/10 blur-[120px]" />

          <div className="relative mx-auto grid max-w-7xl items-center gap-14 px-6 py-24 md:grid-cols-2 md:py-32">
            <div>
              <p className="mb-6 inline-flex items-center gap-2 rounded-full border border-sandal-300/30 bg-sandal-500/10 px-4 py-2 text-xs font-semibold tracking-[0.18em] text-sandal-300">
                <TrendingUp size={15} />
                {landingContent.hero.eyebrow}
              </p>

              <h1 className="max-w-2xl text-5xl font-bold leading-[1.12] tracking-tight md:text-6xl">
                {landingContent.hero.title}
                <span className="block text-sandal-300">
                  {landingContent.hero.highlight}
                </span>
              </h1>

              <p className="mt-7 max-w-xl text-base leading-8 text-muted md:text-lg">
                {landingContent.hero.description}
              </p>

              <div className="mt-10 flex flex-wrap gap-4">
                <Button href={ROUTES.register}>
                  Get Started <ArrowRight className="ml-2" size={18} />
                </Button>

                <Button href="#how-it-works" variant="secondary">
                  Discover How It Works
                </Button>
              </div>

              <p className="mt-7 text-sm text-muted">
                Independent research insights. Your decisions remain yours.
              </p>
            </div>

            <div className="relative">
              <div className="rounded-3xl border border-white/10 bg-navy-900/90 p-6 shadow-2xl shadow-black/30 md:p-8">
                <div className="flex items-center justify-between border-b border-white/10 pb-5">
                  <div>
                    <p className="text-sm text-muted">Research intelligence</p>
                    <h2 className="mt-1 text-xl font-semibold">
                      Company overview
                    </h2>
                  </div>

                  <div className="rounded-xl bg-sandal-500/15 p-3 text-sandal-300">
                    <ChartNoAxesCombined size={24} />
                  </div>
                </div>

                <div className="mt-6">
                  <p className="text-xs font-semibold tracking-widest text-muted">
                    RESEARCH FRAMEWORK
                  </p>

                  <div className="mt-4 space-y-3">
                    {[
                      ["Fundamental analysis", "Financial health"],
                      ["Technical analysis", "Price indicators"],
                      ["Market sentiment", "News and sentiment"],
                      ["Risk assessment", "Potential risk factors"],
                    ].map(([label, detail]) => (
                      <div
                        key={label}
                        className="flex items-center justify-between gap-4 rounded-xl border border-white/10 bg-navy-950/70 px-4 py-4"
                      >
                        <div className="flex items-center gap-3">
                          <span className="h-2 w-2 rounded-full bg-sandal-400" />
                          <span className="text-sm font-medium">{label}</span>
                        </div>
                        <span className="text-xs text-muted">{detail}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="mt-6 rounded-2xl border border-sandal-300/20 bg-sandal-500/10 p-5">
                  <div className="flex items-center gap-2 text-sandal-300">
                    <BrainCircuit size={18} />
                    <span className="text-sm font-semibold">
                      AI-powered research
                    </span>
                  </div>

                  <p className="mt-2 text-sm leading-6 text-muted">
                    Multiple specialist AI agents contribute to a structured
                    financial research report.
                  </p>
                </div>
              </div>

              <div className="absolute -bottom-5 -right-3 hidden items-center gap-3 rounded-xl border border-white/10 bg-navy-800 px-5 py-4 shadow-xl md:flex">
                <Mail className="text-sandal-300" size={22} />
                <div>
                  <p className="text-sm font-semibold">Reports by email</p>
                  <p className="text-xs text-muted">
                    Research delivered to you
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section id="features" className="bg-navy-900/60 px-6 py-24">
          <div className="mx-auto max-w-7xl">
            <SectionHeading
              eyebrow="WHAT WE OFFER"
              title="Research with greater perspective"
              description="Bring together different dimensions of financial research in one intelligent platform."
            />

            <div className="grid gap-6 md:grid-cols-3">
              {landingContent.features.map((feature) => (
                <FeatureCard
                  key={feature.id}
                  title={feature.title}
                  description={feature.description}
                  icon={featureIcons[feature.id as keyof typeof featureIcons]}
                />
              ))}
            </div>
          </div>
        </section>

        <section id="how-it-works" className="px-6 py-24">
          <div className="mx-auto max-w-7xl">
            <SectionHeading
              eyebrow="THE PROCESS"
              title="From company search to research report"
              description="A straightforward research workflow designed to help you understand the bigger picture."
            />

            <div className="grid gap-6 md:grid-cols-3">
              {researchSteps.map((step) => (
                <article
                  key={step.number}
                  className="rounded-2xl border border-white/10 bg-navy-900 p-7"
                >
                  <p className="text-sm font-bold tracking-widest text-sandal-300">
                    STEP {step.number}
                  </p>

                  <h3 className="mt-5 text-xl font-semibold">
                    {step.title}
                  </h3>

                  <p className="mt-3 leading-7 text-muted">
                    {step.description}
                  </p>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section className="px-6 pb-24">
          <div className="mx-auto flex max-w-7xl flex-col gap-8 rounded-3xl border border-sandal-300/20 bg-navy-900 p-8 md:flex-row md:items-center md:justify-between md:p-12">
            <div className="max-w-2xl">
              <div className="flex items-center gap-3 text-sandal-300">
                <ShieldCheck size={22} />
                <span className="text-sm font-semibold tracking-widest">
                  RESEARCH, NOT AUTOMATED TRADING
                </span>
              </div>

              <h2 className="mt-5 text-3xl font-bold">
                Understand the research. Make your own decisions.
              </h2>

              <p className="mt-4 leading-7 text-muted">
                MarketMind AI provides informational financial research. It
                does not execute trades or replace independent financial
                judgement.
              </p>
            </div>

            <Button href={ROUTES.register}>
              Start Exploring <ArrowRight className="ml-2" size={18} />
            </Button>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
}
