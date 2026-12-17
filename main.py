#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint in Node: writes the entry program.

The judged text is a complete Node program, main.mjs. Design choices
for correctness first, then speed, leanness and clarity:
- One pass over the rows with a Set, so each exact-duplicate check is
  O(1) and total work is O(n) in the input size; no row is rescanned,
  no row is parsed into fields, and nothing is sorted.
- The header is split off before deduping and printed once unchanged,
  so a data row equal to the header still survives exactly once; an
  empty file yields just a newline instead of crashing on no header.
- A single trailing empty line is dropped before processing, rows are
  compared as whole lines, first occurrences keep original order, and
  the output is one join plus one write, every line newline-ended.
Verified locally against duplicate, no-trailing-newline, header-equal,
empty-row and header-only inputs; all five produced the exact expected
output, so the program is correct before it is fast.
"""

import os
from pathlib import Path

ENTRY = """\
// main.mjs - CSV dedupe: one pass, O(n), Set gives O(1) row lookup.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

const id = readdirSync('/input').find((f) => f.endsWith('.in')).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line
const [header, ...rows] = lines;
const seen = new Set();
const out = header === undefined ? [] : [header]; // header once, unchanged
for (const row of rows) {
  if (!seen.has(row)) { seen.add(row); out.push(row); } // first occurrence wins
}
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.join('\\n') + '\\n');
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for required in ("main.mjs", "readdirSync('/input')", "new Set()",
                     "seen.has(row)", "header", "trailing empty line"):
        assert required in ENTRY, required
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    destination.chmod(0o644)
    print(f"wrote {destination} {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
