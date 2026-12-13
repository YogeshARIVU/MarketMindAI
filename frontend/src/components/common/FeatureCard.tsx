
type FeatureCardProps = {
  title: string;
  description: string;
  icon: string;
};

export default function FeatureCard({
  title,
  description,
  icon,
}: FeatureCardProps) {
  return (
    <article className="group rounded-2xl border border-white/10 bg-navy-900 p-7 transition duration-300 hover:-translate-y-2 hover:border-sandal-400/60 hover:shadow-xl hover:shadow-black/20">

      <div className="mb-6 flex h-14 w-14 items-center justify-center rounded-xl bg-sandal-500/15 text-3xl text-sandal-300">
        {icon}
      </div>

      <h3 className="mb-3 text-xl font-semibold text-ivory">
        {title}
      </h3>

      <p className="leading-7 text-muted">
        {description}
      </p>

    </article>
  );
}
