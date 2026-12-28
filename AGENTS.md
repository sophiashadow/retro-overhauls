# AGENTS.md — retro-overhauls

Canonical instruction file for this repository. `CLAUDE.md`, `GEMINI.md`, and `.cursor/rules/agents.mdc` point here; do not duplicate rules in those files.

## Purpose & Stack
- **Purpose:** Custom ROM-hack patcher scripts, emulator tuning configs (NetherSX2 & RetroArch), CRC-matched `.pnach` patches, and changelogs for Android ARM64 & Linux.
- **Stack:** Python 3 stdlib only (zero external dependencies).

## Invariants
- Never commit, link, or bundle ROMs, ISOs, CHDs, BIOS files, memory cards, or saves.
- Verify input hashes and PS1 Mode 2 Form 1 EDC/ECC checksums before writing patched outputs.
- Keep patcher scripts stdlib-only.

## Commands
```sh
python3 -m py_compile patchers/*.py
```

## Context, Checkpoints & Step Caps
- Scope each session to one concrete task; stop once verified.
- Read targeted files or line ranges; after 8–10 tool calls or before a phase shift, output a brief 3–5 bullet checkpoint (done, next, key files/lines).
- If blocked after 2 failed approaches, pause and escalate.
- Report only failing test names and root error lines; mark unrun checks `NOT_RUN`.

## Secret Boundaries
- Never read, print, paste, or commit `.env*`, `*.pem`, `*.key`, `*.keystore`, `*.jks`, tokens, or auth files.

## Git Safety
- Inspect `git status` and branch first; preserve unrelated dirty work.
- Use feature branches or `git worktree` when running two agents in parallel.
- Never force-push `main`, rewrite history, or commit/push/release without explicit owner authorization.
