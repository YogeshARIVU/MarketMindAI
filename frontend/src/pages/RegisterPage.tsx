
import { useState, type FormEvent } from "react";
import { ArrowLeft, BrainCircuit } from "lucide-react";
import { Link, useNavigate } from "react-router-dom";
import Button from "../components/ui/Button";
import { ROUTES } from "../config/routes";
import { registerUser } from "../services/authService";

export default function RegisterPage() {
  const navigate = useNavigate();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  function handleRegister(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();

    registerUser({
      name: name.trim(),
      email: email.trim(),
      password,
    });

    navigate(ROUTES.dashboard);
  }

  return (
    <main className="flex min-h-screen items-center justify-center bg-navy-950 px-6 py-12 text-ivory">
      <div className="w-full max-w-md">
        <Link
          to={ROUTES.home}
          className="mb-10 inline-flex items-center gap-2 text-sm text-muted hover:text-sandal-300"
        >
          <ArrowLeft size={16} /> Back to home
        </Link>

        <div className="rounded-3xl border border-white/10 bg-navy-900 p-8 shadow-2xl md:p-10">
          <div className="mb-8 flex h-14 w-14 items-center justify-center rounded-2xl bg-sandal-500/15 text-sandal-300">
            <BrainCircuit size={30} />
          </div>

          <p className="text-xs font-semibold tracking-[0.2em] text-sandal-300">
            MARKETMIND AI
          </p>

          <h1 className="mt-3 text-3xl font-bold">Create your account</h1>

          <p className="mt-3 text-sm leading-6 text-muted">
            Start exploring intelligent financial research and personalized reports.
          </p>

          <form className="mt-8 space-y-5" onSubmit={handleRegister}>
            <div>
              <label className="mb-2 block text-sm font-medium">
                Full name
              </label>
              <input
                type="text"
                required
                autoComplete="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Your full name"
                className="w-full rounded-xl border border-white/10 bg-navy-950 px-4 py-3.5 text-ivory outline-none transition focus:border-sandal-400"
              />
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium">
                Email address
              </label>
              <input
                type="email"
                required
                autoComplete="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                className="w-full rounded-xl border border-white/10 bg-navy-950 px-4 py-3.5 text-ivory outline-none transition focus:border-sandal-400"
              />
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium">
                Password
              </label>
              <input
                type="password"
                required
                minLength={6}
                autoComplete="new-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Create a password"
                className="w-full rounded-xl border border-white/10 bg-navy-950 px-4 py-3.5 text-ivory outline-none transition focus:border-sandal-400"
              />
            </div>

            <Button>Create Account</Button>
          </form>

          <p className="mt-7 text-center text-sm text-muted">
            Already registered?{" "}
            <Link
              to={ROUTES.login}
              className="font-semibold text-sandal-300 hover:text-sandal-400"
            >
              Sign in
            </Link>
          </p>
        </div>

        <p className="mt-6 text-center text-xs text-muted">
          MarketMind AI · Intelligent Financial Research
        </p>
      </div>
    </main>
  );
}
