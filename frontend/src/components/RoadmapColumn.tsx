import type { RoadmapPhase } from "@/lib/portal-data";

export function RoadmapColumn({ phase }: { phase: RoadmapPhase }) {
  return (
    <article className="roadmapColumn">
      <span>{phase.label}</span>
      <h3>{phase.title}</h3>
      <ul>
        {phase.items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </article>
  );
}
