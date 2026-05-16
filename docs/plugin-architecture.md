# Plugin-Ready Architecture

The MVP is a modular monolith with explicit extension boundaries. Plugins are
not executed at runtime yet; they are represented as metadata and future API
contracts.

## Rules

- Plugins must not import core repositories or database sessions.
- Plugins must communicate through approved service interfaces.
- Plugins must declare required capabilities before activation.
- Admins approve plugins before they can be exposed to users.
- Student-contributed plugin code stays isolated from core modules.

## Planned Extension Points

- `assignment_submission_validator`
- `notebook_review`
- `dataset_task`
- `model_evaluation`
- `portfolio_renderer`
- `analytics_widget`

## Initial Metadata

Each future plugin should declare:

- Name and description.
- Owner role.
- Required capabilities.
- Extension point.
- Activation status.
