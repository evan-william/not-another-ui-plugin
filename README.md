<p align="center">
  <img src="assets/icons/claude.svg" width="30" height="30" alt="Claude">&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/openai-dark.svg">
    <img src="assets/icons/openai-light.svg" width="30" height="30" alt="OpenAI / Codex">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/icons/gemini.svg" width="30" height="30" alt="Gemini">&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/cursor-dark.svg">
    <img src="assets/icons/cursor-light.svg" width="30" height="30" alt="Cursor">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/grok-dark.svg">
    <img src="assets/icons/grok-light.svg" width="30" height="30" alt="Grok">
  </picture>&nbsp;&nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/windsurf-dark.svg">
    <img src="assets/icons/windsurf-light.svg" width="30" height="30" alt="Windsurf">
  </picture>
</p>

# not-another-ui-skill

Tired of default UI skills, so we wrote our own UI skills for agents.

26 modular `SKILL.md` files that give coding agents concrete UI direction, anti-slop design rules, and production engineering standards. Works with Codex, Claude Code, Cursor, Gemini CLI, Windsurf, Grok, and any framework that reads `SKILL.md`.

Each skill uses progressive disclosure: a short `SKILL.md` router loads detailed references, playbooks, checklists, and deterministic verification scripts only when the task needs them.

---

## Skills

| Skill | Pack | Description |
|---|---|---|
| `orchestrator` | Core | Routes non-trivial tasks to the right playbook, effort level, and skill chain |
| `token-efficiency` | Core | Cuts context and token overhead through progressive disclosure without losing quality |
| `ui-reference-library` | UI | Evidence-based catalog of real tech and creative sites (principles, never copied assets) |
| `design-system` | UI | Semantic tokens, type scales, component primitives, and dark mode foundations |
| `motion` | UI | Purposeful animations and micro-interactions with performance and reduced-motion budgets |
| `accessibility` | UI | WCAG audits, keyboard flows, contrast checks, and remediation rules |
| `ux-writing` | UI | Clear microcopy, error states, empty states, and Indonesian/English localization |
| `theme-creative` | UI | Expressive, editorial, brutalist, music-app, and bold campaign interfaces |
| `theme-professional` | UI | Calm, trustworthy B2B, enterprise, and SaaS interfaces |
| `theme-portfolio` | UI | Case-study-driven websites for developers, designers, and creators |
| `theme-dashboard` | UI | Dense analytics, admin panels, and monitoring views built for fast scanning |
| `theme-webapp` | UI | Interactive web apps: CRUD workflows, editors, collaboration, and onboarding |
| `theme-product-landing` | UI | Product launch pages with structured scroll storytelling |
| `theme-commerce` | UI | Storefronts and marketplaces: catalogs, carts, and checkout without dark patterns |
| `frontend-engineering` | Engineering | Production frontend architecture (React, Next.js, Vue, Svelte), state, and data fetching |
| `backend-api` | Engineering | API contracts, service layers, authentication, background jobs, and webhooks |
| `database` | Engineering | Relational schemas, zero-downtime migrations, query tuning, and backup safety |
| `architecture-planning` | Engineering | Technical specs, system design, ADRs, trade-offs, and task breakdowns |
| `ai-features` | Engineering | LLM integrations: prompting, tool use, RAG pipelines, evals, and guardrails |
| `security` | Quality | Defensive threat modeling, secure coding patterns, and application security audits |
| `privacy-compliance` | Quality | Privacy by design and compliance checklists (GDPR, UU PDP) |
| `testing-qa` | Quality | Test strategy and verifiable proof that user flows actually work |
| `performance` | Quality | Measure-first frontend and backend profiling and optimization |
| `devops-observability` | Quality | CI/CD pipelines, safe deployments, rollbacks, monitoring, and incident response |
| `code-review` | Quality | Critical diff and PR reviews anchored to files, lines, and failure modes |
| `debugging` | Quality | Scientific root-cause investigation before applying targeted fixes |

---

## Installation

Install only the skills or packs you need into your agent's skill directory:

```bash
# Codex (project or global)
cp -r skills/<skill-name> .agents/skills/
# or $HOME/.agents/skills/

# Claude Code (project or global)
cp -r skills/<skill-name> .claude/skills/
# or $HOME/.claude/skills/
```

For Cursor or Windsurf, reference the chosen `SKILL.md` or pack inside your project rules directory.

---

## Skill Structure

Every skill follows a uniform layout so agents never load bulky references unnecessarily:

```text
skills/<skill-name>/
├── SKILL.md       # Short router: triggers, routing table, non-negotiable rules
├── references/    # Domain detail, loaded only when needed
├── playbooks/     # Step-by-step execution per task type
├── checklists/    # Verifiable QA gates before marking work done
├── templates/     # Ready-to-use scaffolds
├── scripts/       # Deterministic checks (contrast, validation, catalog lookup)
└── evals/         # Trigger tests and with-vs-without skill tasks
```

---

## Contributing

Bug reports, before/after UI comparisons, and skill improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for skill conventions and PR guidelines, and [SECURITY.md](SECURITY.md) for reporting security issues privately.

---

## License

[MIT](LICENSE)
