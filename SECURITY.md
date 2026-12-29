# Security Policy

## Reporting a vulnerability

Report security vulnerabilities privately through [GitHub's private vulnerability reporting form](https://github.com/evan-william/not-another-ui-skill/security/advisories/new).

Please **do not** open a public GitHub issue for a security vulnerability, as public issues expose details before a fix is available.

When reporting, include:

- The affected file(s) or skill(s).
- Steps to reproduce or a minimal proof of concept.
- Potential impact (e.g., secret exposure, unintended command execution, prompt injection).

## Scope

Everything in this repository is in scope, including:

- Skill files (`SKILL.md`, `references/`, `playbooks/`, `checklists/`, `templates/`), especially instructions that could act as prompt-injection vectors or cause an agent to run unintended commands, exfiltrate secrets, or access files outside the target workspace.
- Local scripts and tooling (`scripts/`), including unsafe file writes, path traversal, or dependency/supply-chain issues.
- Repository GitHub Actions workflows and configuration.

Vulnerabilities in third-party agent harnesses themselves (such as Codex, Claude Code, Cursor, Gemini CLI, Windsurf, or Grok) are out of scope here and should be reported to their respective vendors.

## Supported versions

Only the latest state on `main` (and the latest release, once tagged) receives security fixes.
