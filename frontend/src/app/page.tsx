import {
  BarChart3,
  BookOpen,
  Boxes,
  CheckCircle2,
  GraduationCap,
  Layers3,
  ShieldCheck,
  UploadCloud,
  UserCog,
} from "lucide-react";
import { MetricCard } from "@/components/MetricCard";
import { RolePanel } from "@/components/RolePanel";
import { RoadmapColumn } from "@/components/RoadmapColumn";
import { SectionHeader } from "@/components/SectionHeader";
import { dashboardMetrics, mvpFeatures, phases, roles } from "@/lib/portal-data";

export default function Home() {
  return (
    <main className="shell">
      <aside className="sidebar" aria-label="Portal navigation">
        <div className="brand">
          <div className="brandMark">D</div>
          <div>
            <strong>DSE Portal</strong>
            <span>Academic core</span>
          </div>
        </div>

        <nav className="navList">
          <a className="navItem active" href="#overview">
            <BookOpen size={18} /> Overview
          </a>
          <a className="navItem" href="#roles">
            <UserCog size={18} /> Roles
          </a>
          <a className="navItem" href="#mvp">
            <CheckCircle2 size={18} /> MVP
          </a>
          <a className="navItem" href="#roadmap">
            <Layers3 size={18} /> Roadmap
          </a>
        </nav>

        <div className="pluginNote">
          <Boxes size={18} />
          <p>Plugin boundaries are prepared now; runtime plugins arrive after the academic core is stable.</p>
        </div>
      </aside>

      <section className="workspace">
        <header className="topbar">
          <div>
            <p>Program workspace</p>
            <h1>DSE educational portal foundation</h1>
          </div>
          <a className="apiButton" href="http://localhost:8000/docs">
            API docs
          </a>
        </header>

        <section id="overview" className="heroPanel">
          <div>
            <h2>One place for courses, assignments, analytics, and portfolios.</h2>
            <p>
              Designed as a modular academic portal first, with safe extension points for future
              student-built plugins and AI/ML educational workflows.
            </p>
            <div className="heroActions">
              <a href="#mvp">Review MVP</a>
              <a href="#roadmap" className="secondaryAction">
                See phases
              </a>
            </div>
          </div>
          <div className="workflowCard" aria-label="Core workflow">
            <div className="workflowStep">
              <GraduationCap size={20} />
              Course and cohort setup
            </div>
            <div className="workflowStep">
              <UploadCloud size={20} />
              Assignment submission
            </div>
            <div className="workflowStep">
              <BarChart3 size={20} />
              Progress analytics
            </div>
            <div className="workflowStep">
              <ShieldCheck size={20} />
              Isolated plugin APIs
            </div>
          </div>
        </section>

        <section className="metricsGrid" aria-label="Portal metrics">
          {dashboardMetrics.map((metric) => (
            <MetricCard key={metric.label} {...metric} />
          ))}
        </section>

        <section id="roles" className="contentSection">
          <SectionHeader
            title="Roles and permissions"
            description="RBAC keeps daily academic work separate from future contributor capabilities."
          />
          <div className="roleGrid">
            {roles.map((role) => (
              <RolePanel key={role.name} role={role} />
            ))}
          </div>
        </section>

        <section id="mvp" className="contentSection splitSection">
          <div>
            <SectionHeader
              title="MVP features"
              description="The first release focuses on workflows the program needs every week."
            />
            <ul className="featureList">
              {mvpFeatures.map((feature) => (
                <li key={feature}>
                  <CheckCircle2 size={18} />
                  {feature}
                </li>
              ))}
            </ul>
          </div>
          <div className="nonGoals">
            <h3>Postpone</h3>
            <p>
              Plugin marketplace, runtime student code, AI grading, LMS sync, chat, mobile apps,
              payments, certificates, and predictive analytics.
            </p>
          </div>
        </section>

        <section id="roadmap" className="contentSection">
          <SectionHeader
            title="First three phases"
            description="Academic reliability first, then analytics and portfolios, then plugin readiness."
          />
          <div className="roadmapGrid">
            {phases.map((phase) => (
              <RoadmapColumn key={phase.title} phase={phase} />
            ))}
          </div>
        </section>
      </section>
    </main>
  );
}
