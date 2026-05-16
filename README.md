# DSE Portal

Modular educational portal for a Data Science and Engineering program.

The foundation is intentionally academic-core first: courses, cohorts, assignments,
submissions, analytics, and portfolios are core modules. Plugin and AI/ML workflows
are prepared through explicit boundaries and metadata, but runtime plugins are not
part of the MVP.

## Stack

- Frontend: Next.js, TypeScript, CSS modules/global CSS
- Backend: FastAPI, Pydantic, SQLAlchemy, PostgreSQL
- Infrastructure: Docker and Docker Compose
- Testing: pytest for important backend domain logic

## Project Layout

```text
backend/      FastAPI API, domain services, repositories, tests
frontend/     Next.js App Router dashboard UI
docs/         Product and plugin architecture notes
docker-compose.yml
```

## Local Development

```bash
docker compose up --build
```

Services:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

## Current Foundation

- Role-based access control primitives.
- Modular backend domains for users, courses, assignments, analytics, portfolios,
  and plugins.
- Thin FastAPI route handlers using service and repository layers.
- Next.js dashboard shell with role-focused views and MVP roadmap.
- Plugin-readiness documentation and extension metadata model.
