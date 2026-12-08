#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
Deterministic: the same bytes on every run, verified against a pinned
SHA-256 and byte count before the program reports success.
"""

import hashlib
import os
import sys

FORMULA = """You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL] for [USER] on [STACK: TypeScript 5, Node 22, Vitest].

Non-negotiable rules:
1. Strict mode, noImplicitAny, exactOptionalPropertyTypes. No any, as, @ts-ignore, non-null !, or eval. Every value typed, every function with an explicit return type.
2. Errors are values: Result<T, E> with typed errors. No thrown exceptions across module boundaries, no silent catch, no console.log in shipped code.
3. Tests first: a Vitest file per module, 85%+ branch coverage, every error path tested, no test that passes on an empty implementation.
4. Small units: files 200 lines or fewer, functions 30 or fewer, one job each. No dead code, TODOs, or placeholders.

Verify, then ship: run `npm run typecheck && npm run lint && npm run test && npm run build`, then paste the output. A failed gate means fix the code, never the gate. No green output, no shipped. Variants: [STACK] may be React+Vite, Next.js, or a Node CLI; the gates never change."""

# Pinned by the author: measured from the first trial run, 996 bytes.
EXPECTED_SHA256 = "1a6e9103f0bbad55ddccafa041e70a6074fe1a377f8f0e9351307ab55405d43a"
EXPECTED_BYTES = 996


def main() -> int:
    text = FORMULA
    data = text.encode("utf-8")
    if not 1 <= len(data) <= 1000:
        print(f"gate fail: {len(data)} bytes, need 1-1000", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("gate fail: blank or padded text", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        print(f"hash mismatch: {digest} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if EXPECTED_BYTES and len(data) != EXPECTED_BYTES:
        print(f"size mismatch: {len(data)} != {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(data)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
