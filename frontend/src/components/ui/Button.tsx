
import type { ReactNode } from "react";

type ButtonProps = {
  children: ReactNode;
  href?: string;
  variant?: "primary" | "secondary";
};

export default function Button({
  children,
  href,
  variant = "primary",
}: ButtonProps) {
  const styles = {
    primary:
      "bg-sandal-500 text-white hover:bg-sandal-400 shadow-lg shadow-sandal-500/20",
    secondary:
      "border border-white/20 text-ivory hover:border-sandal-300 hover:text-sandal-300",
  };

  const className = `
    inline-flex items-center justify-center
    rounded-lg px-7 py-3.5 font-semibold
    transition duration-300
    ${styles[variant]}
  `;

  if (href) {
    return (
      <a href={href} className={className}>
        {children}
      </a>
    );
  }

  return <button className={className}>{children}</button>;
}
