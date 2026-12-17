# Drafts

The judged text is the JavaScript program in `main.py`, written to
`/output/entry.txt` (gate: 1–1000 UTF-8 characters). Correctness first,
then efficiency, then clarity.

## Draft 1 — Set + filter (rejected: too clever)

```js
const fs = require('fs');
const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const seen = new Set();
const cleaned = records
  .filter((record) => !seen.has(record.id) && seen.add(record.id))
  .sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(cleaned));
```

Correct and O(n + m log m), but `seen.add(...)` returning the Set as a
truthy filter value is a trick a reader must decode, and `a.id - b.id`
invites a needless overflow question at the safe-integer extremes.

## Draft 2 — plain object keyed by id (rejected: coercion traps)

```js
const byId = {};
for (const record of records) byId[record.id] ??= record;
const cleaned = Object.values(byId).sort((a, b) => a.id - b.id);
```

Shorter, but ids become string keys: `-0`/`0` and large safe integers
rely on key coercion, integer-like keys get reordered by the engine,
and inherited properties (`__proto__`-style hazards in general) make a
plain object the wrong dictionary. A `Map` says exactly what is meant.

## Final — Map, first record wins (in `main.py`)

- `fs.readFileSync(0, 'utf8')` reads stdin in one call; `JSON.parse`
  accepts the always-valid input, including `[]` and surrounding
  whitespace/newlines.
- One pass with `Map.has`/`set`: the first record for each id is kept,
  later duplicates (whatever data they carry) are dropped. `Map` keys
  compare numerically, so `-0` and `0` are the same id.
- Explicit `<`/`>` comparator: ascending numeric order, negatives
  before zero, no subtraction-overflow doubt at ±(2^53 − 1).
- Records are never rebuilt or trimmed, so every field — nested
  objects, arrays, nulls, unicode — is preserved by `JSON.stringify`.
- Complexity O(n + m log m) time, O(m) extra space (m = survivors);
  standard library only (`node:fs`), Node.js 22 compatible.
