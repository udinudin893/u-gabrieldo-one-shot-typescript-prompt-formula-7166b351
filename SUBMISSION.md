# Submission notes — One-Shot TypeScript Prompt Formula

- Slug: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
- Title: One-Shot TypeScript Prompt Formula
- Pot: $2.00, 10 paid places (1st $0.63 … 10th $0.02)
- Deadline: 9 Dec 2026 07:05 WIB (blind round 1 cutoff 8 Dec 15:05 WIB)
- Quota (API, morning of 8 Dec 2026): can_submit=true, day cap 5 left 5, hard limit 40 left 40
- Repo: https://github.com/udinudin893/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
- Commit: 15b7b7f062388467c6c4811061331eb5c28dad06 (branch master)
- Account: @udinudin893; entry wallet 3D189efmGgTWxjh8QSpDaLuDsLjSBNMKopTteFyvcPyd

## Candidate formulas (all verified with python len(), 1–1000 chars)

- A — 891 chars. Numbered-rules prompt, [APP]/[STACK] placeholders, gate with
  "fix the code, never weaken the rule", proof list (build log, lint, test report,
  files changed, run instructions).
- B — 815 chars. {APP}/{USERS}/{STACK} parameters, TDD-first ("failing test before
  each feature"), proof includes a manual smoke test, "stop, don't ship around it".
- C — 907 chars (908 incl. trailing newline in entry.txt). Labelled sections
  ROLE/TASK/CONSTRAINTS/TESTS/GATE/VERIFY/PROOF/ADAPT; gate run twice (after build
  + after clean checkout); `--minimal` / `--strict` variants.
- D — 924 chars. Conversational, clean-rebuild self-check, "never edit a test to
  make it pass"; weakens edge-case tests for a "throwaway spike".
- E — 966 chars. PROJECT/STACK/GOAL header template, test-first, clean-state gate;
  longest, and softens the test list for prototypes.

## Ranking (against the judge's brief, in its order)

1. **C — picked.** Strongest on every criterion: most scannable structure, the
   only one that names the verification loop twice over (run the gate after the
   build AND after a clean checkout), the most explicit proof list, and the
   clearest adaptability (placeholders + two named variants). Zero escape hatches
   named concretely (any, as-casts, @ts-ignore, !).
2. A — close second; same coverage, slightly less explicit verification and
   adaptability.
3. B — concrete and paste-ready, but the verification loop is a single pass and
   the parameters sit at the end rather than up front.
4. E — very reusable header, but the longest and it softens testing for
   prototypes.
5. D — good guards ("never edit a test to pass"), but it permits dropping edge
   cases for spikes, which undercuts the no-escape-hatch stance.

## Committed formula (candidate C, 908 chars incl. trailing newline)

ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES] — on [STACK].
CONSTRAINTS: strict TypeScript, zero escape hatches (no any, no as-casts to bypass
types, no @ts-ignore, no !). Errors are explicit: every failure path returns a
typed error or throws a named Error; no empty catch blocks, no ignored rejections.
TESTS: unit-test every branch, integration-test every user flow, and keep tests
green at all times. GATE (non-negotiable): `npm run build && npm run lint && npm test`
must exit 0 with no warnings. VERIFY: run the gate twice — once after building,
once after a clean checkout — and report the full output. PROOF before "shipped":
build log, lint result, test summary (counts + coverage), changed files, and one
command to start the app. ADAPT: replace [APP]/[FEATURES]/[STACK]; add `--minimal`
for a prototype (tests still required) or `--strict` to also require 100% branch
coverage.

## Verification

- Clean env, twice, to two different dirs:
  `env -i MAKEFUN_OUTPUT_DIR=/tmp/tsformula-test1 python3 -P -s main.py`
  `env -i MAKEFUN_OUTPUT_DIR=/tmp/tsformula-test2 python3 -P -s main.py`
- Both outputs byte-identical to each other AND to committed entry.txt.
  SHA-256: 26c461118f759c09f9f46b7f3b3600aaf78266b342b076ab21294f865582dbb2
- Char count: 908 (within the 1–1000 gate), UTF-8, non-whitespace.
- main.py imports only `os` (stdlib); formula is a deterministic literal, no
  network, no randomness.

## Status

Built, committed and pushed. NOT bundled, checked, or submitted — awaiting the
parent agent's judging panel and reviser, then the parent submits.
