import { BarChart3, BookOpen, Boxes, FileCheck2 } from "lucide-react";

export type PortalRole = {
  name: string;
  purpose: string;
  permissions: string[];
};

export type RoadmapPhase = {
  label: string;
  title: string;
  items: string[];
};

export const dashboardMetrics = [
  { label: "MVP modules", value: "6", icon: Boxes },
  { label: "Primary roles", value: "5", icon: BookOpen },
  { label: "Core workflows", value: "4", icon: FileCheck2 },
  { label: "Analytics views", value: "3", icon: BarChart3 },
];

export const roles: PortalRole[] = [
  {
    name: "Student",
    purpose: "Learner in the DSE program.",
    permissions: ["View courses", "Submit assignments", "Manage portfolio"],
  },
  {
    name: "Lecturer",
    purpose: "Instructor who runs course delivery.",
    permissions: ["Create assignments", "Grade submissions", "View analytics"],
  },
  {
    name: "Coordinator",
    purpose: "Program operator across cohorts.",
    permissions: ["Manage enrollments", "Manage courses", "View program analytics"],
  },
  {
    name: "Admin",
    purpose: "System operator and governance owner.",
    permissions: ["Manage users", "Manage RBAC", "Approve plugins"],
  },
  {
    name: "Student Contributor",
    purpose: "Future builder of isolated extensions.",
    permissions: ["Develop plugins", "Use approved APIs", "No direct DB access"],
  },
];

export const mvpFeatures = [
  "Authentication and role-based access control",
  "Users, cohorts, courses, and enrollments",
  "Assignment creation, submission, review, and grading",
  "Student, lecturer, and coordinator dashboards",
  "Completion, missing work, grade, and progress analytics",
  "Basic student portfolio with project links",
  "FastAPI service layer and repository pattern",
  "Plugin boundaries and extension-point documentation",
];

export const phases: RoadmapPhase[] = [
  {
    label: "Phase 1",
    title: "Core Portal Foundation",
    items: [
      "Set up Next.js, FastAPI, PostgreSQL, and Docker Compose.",
      "Implement auth, RBAC, users, cohorts, courses, and enrollments.",
      "Create role-focused dashboards and core backend tests.",
    ],
  },
  {
    label: "Phase 2",
    title: "Assignments And Analytics",
    items: [
      "Add assignment creation, submission, grading, and history.",
      "Build lecturer and coordinator analytics.",
      "Test permissions, grading rules, and analytics calculations.",
    ],
  },
  {
    label: "Phase 3",
    title: "Portfolio And Plugin Readiness",
    items: [
      "Add project-based student portfolios.",
      "Define plugin metadata and extension points.",
      "Prepare AI/ML workflow boundaries for notebooks, datasets, and models.",
    ],
  },
];
