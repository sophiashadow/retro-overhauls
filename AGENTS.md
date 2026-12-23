# Agent instructions

Canonical for this repository. Follow the latest explicit owner instruction.

## Execution
- Check branch, git status, and relevant files first; preserve unrelated work.
- Make the smallest reversible change. Conserve tokens: narrow searches/reads; no broad tours, repeated searches, subagents, web research, dependency installs, or broad tests unless justified.
- Test changed behavior against synthetic fixtures or user-supplied game files only. Never claim validation that did not run.
- Public repo: use a branch and PR; no direct default-branch push, force-push, or history rewrite.
- No release/publication without explicit owner authorization.
- Never commit or link ROMs, ISOs, CHDs, BIOS, saves, copyrighted game assets, personal paths, or device identifiers. Users supply their own legally obtained source files.
- Report exact commit/branch, commands/results, skipped checks, and blockers.

## Patcher/config invariants
- Repository contains original patcher scripts, configs, and documentation only; do not add game images, firmware, BIOS, or save data.
- Preserve source-ROM validation, explicit input/output paths, checksums, and safe failure behavior. Never overwrite an input ROM.
- Keep Python patchers standard-library-only unless owner approves a dependency.
- Emulator configs must remain scoped to their documented core/game/CRC. Do not broaden a per-game override into a global setting without approval.
- Keep controller mappings and hotkeys consistent across documented emulator profiles.
- Preserve upstream attribution and license boundaries. Distinguish original work from community patches/configs.
- Warn about save-state incompatibility when a patch changes game data; do not claim old states are safe.

## Validation
- Run the relevant patcher against a synthetic fixture or owner-provided input, then its documented verifier when available.
- Check config syntax and run tools/lint_nvse.py when relevant. Package only when the requested change requires it.
