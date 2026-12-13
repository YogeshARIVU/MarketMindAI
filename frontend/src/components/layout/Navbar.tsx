
import { navigationLinks } from "../../config/navigation";
import Button from "../ui/Button";

export default function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b border-white/10 bg-navy-950/95 backdrop-blur-lg">
      <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">

        <a href="/" className="text-2xl font-bold">
          MarketMind
          <span className="text-sandal-400"> AI.</span>
        </a>

        <div className="hidden items-center gap-8 md:flex">
          {navigationLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm text-muted transition hover:text-sandal-300"
            >
              {link.label}
            </a>
          ))}
        </div>

        <Button href="/register">
          Get Started
        </Button>

      </nav>
    </header>
  );
}
