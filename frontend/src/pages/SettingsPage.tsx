
import { ArrowLeft, Bell, Mail, UserRound } from "lucide-react";
import { Link } from "react-router-dom";
import { ROUTES } from "../config/routes";

export default function SettingsPage() {
  return (
    <main className="min-h-screen bg-navy-950 px-6 py-10 text-ivory">
      <div className="mx-auto max-w-4xl">
        <Link to={ROUTES.dashboard} className="inline-flex items-center gap-2 text-sm text-muted hover:text-sandal-300">
          <ArrowLeft size={16} /> Dashboard
        </Link>

        <div className="mt-10">
          <p className="text-sm font-semibold tracking-widest text-sandal-300">PREFERENCES</p>
          <h1 className="mt-3 text-3xl font-bold">Settings</h1>
          <p className="mt-2 text-muted">Manage your profile and research report preferences.</p>
        </div>

        <section className="mt-10 rounded-2xl border border-white/10 bg-navy-900 p-7">
          <div className="flex items-center gap-3">
            <UserRound className="text-sandal-300" />
            <h2 className="text-lg font-semibold">Profile information</h2>
          </div>

          <div className="mt-6 grid gap-5 sm:grid-cols-2">
            <div>
              <label className="mb-2 block text-sm text-muted">Full name</label>
              <input
                type="text"
                placeholder="Your name"
                className="w-full rounded-xl border border-white/10 bg-navy-950 px-4 py-3 text-ivory outline-none focus:border-sandal-400"
              />
            </div>

            <div>
              <label className="mb-2 block text-sm text-muted">Email address</label>
              <input
                type="email"
                placeholder="you@example.com"
                className="w-full rounded-xl border border-white/10 bg-navy-950 px-4 py-3 text-ivory outline-none focus:border-sandal-400"
              />
            </div>
          </div>
        </section>

        <section className="mt-6 rounded-2xl border border-white/10 bg-navy-900 p-7">
          <div className="flex items-center gap-3">
            <Bell className="text-sandal-300" />
            <h2 className="text-lg font-semibold">Research notifications</h2>
          </div>

          <div className="mt-6 space-y-5">
            <label className="flex items-start gap-3">
              <input type="checkbox" defaultChecked className="mt-1 accent-[#B65E4A]" />
              <span>
                <span className="block font-medium">Daily research reports</span>
                <span className="mt-1 block text-sm text-muted">Receive a daily summary of your selected companies.</span>
              </span>
            </label>

            <label className="flex items-start gap-3">
              <input type="checkbox" defaultChecked className="mt-1 accent-[#B65E4A]" />
              <span>
                <span className="block font-medium">Important research updates</span>
                <span className="mt-1 block text-sm text-muted">Receive email updates when a new research report is generated.</span>
              </span>
            </label>
          </div>

          <div className="mt-7 flex items-center gap-3 rounded-xl border border-sandal-300/20 bg-sandal-500/10 p-4">
            <Mail className="shrink-0 text-sandal-300" size={20} />
            <p className="text-sm leading-6 text-muted">
              These are preference controls for the frontend demo. Automatic scheduling and persistent settings will be connected to the backend later.
            </p>
          </div>
        </section>

        <button className="mt-6 rounded-xl bg-sandal-500 px-6 py-3 font-semibold text-white hover:bg-sandal-400">
          Save Preferences
        </button>
      </div>
    </main>
  );
}
