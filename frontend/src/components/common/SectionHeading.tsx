
type SectionHeadingProps = {
  eyebrow: string;
  title: string;
  description?: string;
};

export default function SectionHeading({
  eyebrow,
  title,
  description,
}: SectionHeadingProps) {
  return (
    <div className="mb-14 text-center">

      <p className="mb-3 text-sm font-semibold tracking-[0.2em] text-sandal-300">
        {eyebrow}
      </p>

      <h2 className="text-3xl font-bold tracking-tight text-ivory md:text-4xl">
        {title}
      </h2>

      {description && (
        <p className="mx-auto mt-4 max-w-2xl leading-7 text-muted">
          {description}
        </p>
      )}

    </div>
  );
}
