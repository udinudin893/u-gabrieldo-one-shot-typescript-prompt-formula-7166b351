import os

FORMULA = 'ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES] — on [STACK]. CONSTRAINTS: strict TypeScript, zero escape hatches (no any, no as-casts to bypass types, no @ts-ignore, no !). Errors are explicit: every failure path returns a typed error or throws a named Error; no empty catch blocks, no ignored rejections. TESTS: unit-test every branch, integration-test every user flow, and keep tests green at all times. GATE (non-negotiable): `npm run build && npm run lint && npm test` must exit 0 with no warnings. VERIFY: run the gate twice — once after building, once after a clean checkout — and report the full output. PROOF before "shipped": build log, lint result, test summary (counts + coverage), changed files, and one command to start the app. ADAPT: replace [APP]/[FEATURES]/[STACK]; add `--minimal` for a prototype (tests still required) or `--strict` to also require 100% branch coverage.\n'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    # Atomic write: a killed/interrupted run never leaves a partial entry.txt.
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
