<div align="center">

<img src="assets/banner.gif" alt="not-another-ui-skill — Tired of default UI skills, so we wrote our own UI skills for agents." width="100%">

# not-another-ui-skill

**Tired of default UI skills, so we wrote our own UI skills for agents.**

![Skills](https://img.shields.io/badge/skills-26-18181b?style=flat-square&labelColor=09090b)
![Themes](https://img.shields.io/badge/UI%20themes-7-18181b?style=flat-square&labelColor=09090b)
![Targets](https://img.shields.io/badge/agents-Codex%20%26%20Claude%20Code-18181b?style=flat-square&labelColor=09090b)
![Focus](https://img.shields.io/badge/focus-anti--slop%20UI-18181b?style=flat-square&labelColor=09090b)

[Why](#why) · [Skill Packs](#skill-packs) · [The 26 Skills](#the-26-skills) · [How Skills Work](#how-skills-work) · [Design Principles](#design-principles)

</div>

---

## Why

Default UI prompts and generic agent skills tend to produce the same predictable output: washed-out purple gradients, interchangeable SaaS cards, guessed accessibility ratios, and unverified "done" claims.

**not-another-ui-skill** is an opinionated, modular Agent Skills suite built for coding agents (**Codex** and **Claude Code**). Instead of dumping vague aesthetic adjectives into one bloated instruction file, every skill enforces concrete visual direction, checkable quality gates, token-efficient loading, and proof before claiming completion.

| Generic UI skill failure | How `not-another-ui-skill` handles it |
|---|---|
| "Make it look clean and modern" | Explicit design direction, semantic tokens, and a theme-specific playbook |
| Generic AI-slop layouts from memory | Evidence-backed reference catalog with real URLs, observations, and principles |
| One massive prompt polluting context | Short `SKILL.md` router that loads references and checklists only on demand |
| Unverified contrast & broken states | Deterministic scripts and checklists for WCAG contrast, states, and edge cases |
| One-size-fits-all styling | Dedicated skills for 7 distinct UI archetypes—from dashboards to brutalist editorial |

---

## Skill Packs

Skills are organized into focused packs so you only install what your project needs without bloating agent context:

| Pack | Focus | Included Skills |
|---|---|---|
| **Core** | Task routing & context efficiency | `orchestrator`, `token-efficiency` |
| **UI & Design** | Design systems, references, motion, a11y, microcopy, and 7 themes | `ui-reference-library`, `design-system`, `motion`, `accessibility`, `ux-writing`, `theme-*` |
| **Engineering** | Frontend, backend, database, architecture, and LLM features | `frontend-engineering`, `backend-api`, `database`, `architecture-planning`, `ai-features` |
| **Quality & Security** | Threat modeling, privacy, testing, performance, DevOps, review, debugging | `security`, `privacy-compliance`, `testing-qa`, `performance`, `devops-observability`, `code-review`, `debugging` |

---

## The 26 Skills

### Core & Orchestration

| Skill | Purpose |
|---|---|
| `orchestrator` | Routes non-trivial tasks to the right playbook, effort level, and skill chain |
| `token-efficiency` | Reduces context usage and token burn through progressive disclosure without losing quality |

### Design & UI Foundations

| Skill | Purpose |
|---|---|
| `ui-reference-library` | Evidence-based catalog of real-world tech and creative websites (principles, never copied assets) |
| `design-system` | Consistent visual foundations: design tokens, typography scales, component primitives, and dark mode |
| `motion` | Purposeful animation and micro-interactions with strict performance and reduced-motion budgets |
| `accessibility` | WCAG-compliant accessibility audits, keyboard navigation, contrast checks, and remediation |
| `ux-writing` | Clear microcopy, error messages, empty states, and bilingual (Indonesian/English) localization |

### UI Themes (Anti-Slop Archetypes)

| Skill | Purpose |
|---|---|
| `theme-creative` | Expressive, editorial, brutalist, music-app, and bold brand campaign interfaces |
| `theme-professional` | Calm, trustworthy B2B, enterprise, and SaaS product interfaces |
| `theme-portfolio` | Case-study-driven sites for developers, designers, photographers, and creators |
| `theme-dashboard` | Dense analytics, admin panels, and monitoring views built for fast decision-making |
| `theme-webapp` | Interactive web applications: CRUD workflows, editors, collaboration, and onboarding |
| `theme-product-landing` | Product launch and landing pages with cinematic scroll storytelling |
| `theme-commerce` | Storefronts and marketplaces: catalogs, product detail, cart, and checkout without dark patterns |

### Engineering & Architecture

| Skill | Purpose |
|---|---|
| `frontend-engineering` | Production frontend architecture (React, Next.js, Vue, Svelte), state, and data fetching |
| `backend-api` | API contracts, service layers, authentication, background jobs, and webhooks |
| `database` | Relational schemas, zero-downtime migrations, query optimization, and backup safety |
| `architecture-planning` | Technical specs, system design, ADRs, trade-off analysis, and task breakdown |
| `ai-features` | Production LLM features: prompting, tool use, RAG pipelines, evals, and guardrails |

### Quality, Security & Operations

| Skill | Purpose |
|---|---|
| `security` | Defensive threat modeling, secure coding patterns, and application security audits |
| `privacy-compliance` | Privacy by design and compliance checklists (GDPR, UU PDP) |
| `testing-qa` | Test strategy and verifiable proof that user flows actually work |
| `performance` | Measure-first frontend and backend profiling and optimization |
| `devops-observability` | CI/CD pipelines, safe deployments, rollbacks, monitoring, and incident response |
| `code-review` | Critical diff and PR reviews anchored to files, lines, and real failure modes |
| `debugging` | Scientific root-cause investigation before applying targeted fixes |

---

## How Skills Work

Every skill follows a consistent, token-conscious structure built around **progressive disclosure**:

```text
skills/<skill-name>/
├── SKILL.md       # Compact router: triggers, routing table, non-negotiable rules
├── references/    # Deep domain knowledge, loaded only when needed
├── playbooks/     # Step-by-step execution flows per task type
├── checklists/    # Verifiable quality gates before marking work done
├── templates/     # Ready-to-use scaffolds and structures
├── scripts/       # Deterministic checks (contrast, validation, lookups)
└── evals/         # Trigger tests and real-world task benchmarks
```

```mermaid
flowchart LR
    A[User Request] --> B[orchestrator<br>Classifies task & risk]
    B --> C[Loads matching<br>SKILL.md router]
    C --> D[Reads targeted<br>playbook & references]
    D --> E[Implements + runs<br>scripts & checklists]
    E --> F[Verified Output]
```

### Target Agent Directories

When installing skills into a workspace or global profile, they follow the standard agent skill paths:

- **Codex**: `.agents/skills/` (project) or `$HOME/.agents/skills/` (global)
- **Claude Code**: `.claude/skills/` (project) or `$HOME/.claude/skills/` (global)

---

## Design Principles

1. **Anti-slop by default.** Every UI skill rejects generic filler layouts and enforces an explicit aesthetic, spacing, and typography discipline.
2. **Evidence over claims.** Rules are checkable (`4.5:1` contrast, real test output, measured timings) rather than subjective wishes.
3. **Small context footprint.** `SKILL.md` stays short; heavy references and catalogs are loaded only when relevant.
4. **Learn principles, never clone brands.** Reference patterns inspire layout and hierarchy decisions without copying proprietary code, logos, or assets.
5. **Human approval for risk.** Destructive operations, schema migrations, and production actions require explicit confirmation.

---

## Contributing

Contributions, real-world UI comparisons, and issue reports are welcome—especially examples showing before/after UI output, edge cases where a skill triggered poorly, or tighter verification checks.
