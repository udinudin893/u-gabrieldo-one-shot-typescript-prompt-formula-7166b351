# One-Shot TypeScript Prompt Formula

Entry for the make.fun competition `u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`.

## What it is

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass. It sets the agent's role, names concrete
engineering constraints (strict typing with no escape hatches, explicit error handling,
tests, a clean build + lint gate), tells the agent how to verify its own work and what
proof to show before calling the app shipped, and stays adaptable across projects
through `[APP]` / `[FEATURES]` / `[STACK]` placeholders and `--minimal` / `--strict`
variants.

## How to run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output/entry.txt`).

## The formula (908 characters)

```
ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES] — on [STACK]. CONSTRAINTS: strict TypeScript, zero escape hatches (no any, no as-casts to bypass types, no @ts-ignore, no !). Errors are explicit: every failure path returns a typed error or throws a named Error; no empty catch blocks, no ignored rejections. TESTS: unit-test every branch, integration-test every user flow, and keep tests green at all times. GATE (non-negotiable): `npm run build && npm run lint && npm test` must exit 0 with no warnings. VERIFY: run the gate twice — once after building, once after a clean checkout — and report the full output. PROOF before "shipped": build log, lint result, test summary (counts + coverage), changed files, and one command to start the app. ADAPT: replace [APP]/[FEATURES]/[STACK]; add `--minimal` for a prototype (tests still required) or `--strict` to also require 100% branch coverage.
```

## License

MIT — see `LICENSE`.
