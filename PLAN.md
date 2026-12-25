# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

feature-1

## Roadmap

### feature-1 — Initial repository scaffold with product metadata

Status: planned

Acceptance:
- Repository has valid package.json with product name
- README documents product brief and purpose
- PLAN.md tracks implementation roadmap

Implementation: `feature-plan.json created at repository root`

### feature-2 — Core skill catalog structure

Status: planned

Acceptance:
- skills/ directory exists with example skill
- Each skill has SKILL.md frontmatter conforming to schema
- Skills reference well-known books/methods

Implementation: `Create skills/ directory with at least one example skill`

### feature-3 — Basic FastAPI backend endpoint

Status: planned

Acceptance:
- API responds at /health with JSON status
- API responds at /skills listing available skills

Implementation: `Create FastAPI app in app.py`, `Add /health and /skills endpoints`

### feature-4 — Frontend React component showcasing a skill

Status: planned

Acceptance:
- React component renders skill title and description
- Component connects to /skills API endpoint

Implementation: `Create React component in src/`, `Fetch skills from API`

