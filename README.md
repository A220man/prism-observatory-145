# prism-observatory-145 — Ryan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Solve business, design and code problems with the methods of well-known books.

## Overview
67 agent skills, 14 of them guided projects, for Claude, ChatGPT, Codex, Gemini, Grok, Cursor, Copilot and other AI agents.

## Skills Catalog
This repository contains a catalog of agent skills organized by well-known business and design methods. Each skill follows a uniform SKILL.md schema:

- Frontmatter (title, author, references, scoring 0-10)
- Quick Diagnostic
- Common Mistakes
- Scoring 0-10 breakdown

## Repository Structure
```
prism-observatory-145/
├── feature-plan.json    - Implementation roadmap
├── PLAN.md              - High-level plan and roadmap
├── package.json         - Project configuration
├── src/                 - Frontend source
├── skills/              - Skill catalog (each skill is a directory with SKILL.md)
├── app/                 - FastAPI backend
└── docs/                - Additional documentation
```

## Development
- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests

## Reference
Inspired by the skills catalog at https://github.com/wondelai/skills

Maintainer: Ryan Vo <ryandtvo@gmail.com>
