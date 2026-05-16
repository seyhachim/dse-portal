import type { LucideIcon } from "lucide-react";

type MetricCardProps = {
  label: string;
  value: string;
  icon: LucideIcon;
};

export function MetricCard({ label, value, icon: Icon }: MetricCardProps) {
  return (
    <article className="metricCard">
      <Icon size={22} color="#0f766e" />
      <strong>{value}</strong>
      <span>{label}</span>
    </article>
  );
}
