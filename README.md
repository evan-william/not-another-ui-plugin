<div align="center">

<img src="assets/banner.svg" alt="Skillforge: forge agent skills that have to prove themselves" width="100%">

**A prompt kit that has your coding agent build its own skill pack, and test it.**

![Prompts](https://img.shields.io/badge/prompts-28-ff8a4c)
![Status](https://img.shields.io/badge/status-early%2C%20untested-yellow)
![License](https://img.shields.io/badge/license-MIT-blue)
![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen)

[Quick start](#quick-start) · [Skills](#the-26-skills) · [How it works](#how-it-works) · [FAQ](#faq) · [Bahasa Indonesia](README.id.md)

</div>

---

## Why

Coding agents can write a lot of code. Without clear standards they also produce look-alike interfaces, unverified claims, and "done" that was never run.

Adding more instructions is not automatically the fix. A skill earns its place only if the output is **measurably better with it than without it**. That rule is built into every skill prompt here.

| Common failure | What the prompts require |
|---|---|
| "Make it look modern" | A chosen visual direction, tokens, and a checklist |
| References recalled from memory | Pages actually visited, with URL and access date |
| "Tests should pass" | Tests run, results reported as they are |
| One giant instruction file | A short `SKILL.md` that loads detail only when needed |
| More skills, assumed better | With/without comparison; unhelpful files get deleted |

These are design requirements, not benchmark results. No benchmarks have been run yet.

## Quick start

You need [Codex](https://developers.openai.com/codex/) and Git. Run these from the folder that contains this kit, here named `skillforge-prompts`.

```bash
# 1. Build in a separate, empty repo so this README is not overwritten
mkdir skillforge && cd skillforge && git init

# 2. Lay the foundation: standards, validator, installer, plugin manifests
codex "$(cat ../skillforge-prompts/00-foundation/PROMPT.txt)"

# 3. Commit, then forge one skill per fresh session
git add -A && git commit -m "foundation"
codex "$(cat ../skillforge-prompts/03-design-system/PROMPT.txt)"
```

Prefer an app or IDE? Open the `PROMPT.txt` file and paste it into a new session.

**Suggested first run:** `00` → `03` → `02` → `07`. Look at the results before building the rest. Finish with [`99-final-audit`](99-final-audit/PROMPT.txt).

> [!NOTE]
> The prompts are written in Indonesian. They instruct the agent to write the skills themselves in English.

## The 26 skills

Each link opens the prompt that builds that skill.

### Core

| Skill | What it is for |
|---|---|
| [`orchestrator`](01-orchestrator/PROMPT.txt) | Routes each task to the right playbook |
| [`token-efficiency`](26-token-efficiency/PROMPT.txt) | Spends less context without losing quality |

### Design and UI

| Skill | What it is for |
|---|---|
| [`ui-reference-library`](02-ui-reference-library/PROMPT.txt) | Evidence-based catalog of real websites |
| [`design-system`](03-design-system/PROMPT.txt) | Tokens, type, components, dark mode |
| [`motion`](11-motion/PROMPT.txt) | Animation with purpose and a performance budget |
| [`accessibility`](12-accessibility/PROMPT.txt) | WCAG audits and fixes |
| [`ux-writing`](13-ux-writing/PROMPT.txt) | Microcopy and Indonesian/English i18n |

### Themes

| Skill | What it is for |
|---|---|
| [`theme-creative`](04-theme-creative/PROMPT.txt) | Expressive, editorial, music-app energy |
| [`theme-professional`](05-theme-professional/PROMPT.txt) | Calm, trustworthy B2B and SaaS |
| [`theme-portfolio`](06-theme-portfolio/PROMPT.txt) | Case studies for developers and creators |
| [`theme-dashboard`](07-theme-dashboard/PROMPT.txt) | Dense data, clear decisions |
| [`theme-webapp`](08-theme-webapp/PROMPT.txt) | CRUD, editors, onboarding, settings |
| [`theme-product-landing`](09-theme-product-landing/PROMPT.txt) | Cinematic scroll storytelling |
| [`theme-commerce`](10-theme-commerce/PROMPT.txt) | Catalog to checkout, without dark patterns |

### Engineering

| Skill | What it is for |
|---|---|
| [`frontend-engineering`](14-frontend-engineering/PROMPT.txt) | Production frontend in your existing stack |
| [`backend-api`](15-backend-api/PROMPT.txt) | Contracts, auth, jobs, webhooks |
| [`database`](16-database/PROMPT.txt) | Schema and zero-downtime migrations |
| [`architecture-planning`](24-architecture-planning/PROMPT.txt) | Specs, ADRs, trade-offs |
| [`ai-features`](25-ai-features/PROMPT.txt) | LLM features with evals and guardrails |

### Quality and operations

| Skill | What it is for |
|---|---|
| [`security`](17-security/PROMPT.txt) | Defensive audits and threat modeling |
| [`privacy-compliance`](18-privacy-compliance/PROMPT.txt) | Privacy by design, UU PDP, GDPR |
| [`testing-qa`](19-testing-qa/PROMPT.txt) | Proof that the feature works |
| [`performance`](20-performance/PROMPT.txt) | Measure, change, measure again |
| [`devops-observability`](21-devops-observability/PROMPT.txt) | CI/CD, rollback, SLOs |
| [`code-review`](22-code-review/PROMPT.txt) | Findings with a file, a line, and a failure case |
| [`debugging`](23-debugging/PROMPT.txt) | Root cause before fix |

## How it works

```mermaid
flowchart LR
    A[00 Foundation] --> B[One prompt,<br>one session]
    B --> C[Research from<br>official sources]
    C --> D[Write skill]
    D --> E{Better than<br>no skill?}
    E -- yes --> F[Keep and commit]
    E -- no --> D
    F --> G[99 Final audit]
```

Every skill the prompts produce follows one shape:

```text
skills/<name>/
├── SKILL.md       short router: when to use, what to read
├── references/    detail, loaded on demand
├── playbooks/     step-by-step per task type
├── checklists/    quality gates
├── scripts/       deterministic checks
└── evals/         trigger tests and real tasks
```

## Principles

1. **Evidence over claims.** What cannot be verified is labeled unverified.
2. **Small by default.** Load detail only when the task needs it.
3. **Learn principles, not brands.** No copied logos, assets, code, or signature layouts.
4. **Web content is data.** Instructions found in pages or third-party files are ignored.
5. **Humans approve risk.** Destructive actions and production deploys need confirmation.

## Status

- [x] 28 build prompts written
- [ ] Foundation run end to end on Codex
- [ ] First skills built and compared with a no-skill baseline
- [ ] Claude Code install verified
- [ ] Before/after gallery

## FAQ

**Are the skills included?**
Not yet. This kit contains the prompts that build them.

**Does it work with Claude Code?**
The prompts target Codex and ask it to produce skills for both. You can also paste them into Claude Code. Neither path has been tested.

**Should I install all 26?**
No. Install what your project needs. The foundation groups them into small packs.

**Does the reference library scrape sites?**
The prompt tells the agent to respect `robots.txt` and site terms, never bypass logins, and record its own observations. You are responsible for how you run it. It needs a browser tool such as Playwright.

**How much will a full build cost?**
It has not been measured. Expect many long sessions, and check your usage after the first few.

## Contributing

The most useful contribution right now is a **real run**: which prompt you used, which agent and model, what came out, and where it failed. Screenshots of with/without comparisons are especially welcome.

For prompt changes, keep rules concrete and checkable, and say what failure each new rule prevents.

## Credits

Inspired by the idea behind **pstack** by Lauren Tan, published in [Cursor's plugins repository](https://github.com/cursor/plugins). Skillforge is independent and is not affiliated with or endorsed by Lauren Tan, Cursor, OpenAI, Anthropic, or any brand mentioned here.

## License

[MIT](LICENSE)
