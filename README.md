[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Hasanrdp/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Hasanrdp/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass.

`main.py` writes the formula to `/output/entry.txt` (996 characters, inside
the 1–1000 character gate). The program is deterministic: it verifies the
output against a pinned SHA-256 and byte count before reporting success.

## What the formula covers

- **Role and target:** the agent acts as a senior TypeScript engineer building
  `[APP]` for `[USER]` on `[STACK]`, so the same text works for any project
  by filling in three placeholders.
- **Non-negotiable constraints:** strict mode with `noImplicitAny` and
  `exactOptionalPropertyTypes`; no `any`, `as`, `@ts-ignore`, non-null `!`,
  or `eval`; every value typed and every function with an explicit return
  type; errors as `Result<T, E>` values, never thrown exceptions across module
  boundaries; tests first with Vitest at 85%+ branch coverage; small units
  with no dead code, TODOs, or placeholders.
- **Verification loop:** the agent runs `npm run typecheck && npm run lint
  && npm run test && npm run build` and pastes the output as proof. A failed
  gate means fixing the code, never weakening the gate — no green output, no
  shipped.
- **Variants:** `[STACK]` may be React+Vite, Next.js, or a Node CLI; the
  gates never change.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, 996 bytes
```
