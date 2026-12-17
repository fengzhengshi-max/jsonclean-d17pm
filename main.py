"""JSON Cleanup Sprint: write the Node.js program to /output/entry.txt.

The entry text is the JavaScript program itself (1-1000 characters):
it reads a JSON array from stdin, keeps the first record for each id,
sorts survivors by ascending numeric id, and writes the JSON array to
stdout with every field preserved. See DRAFTS.md for alternatives.
"""

import os

PROGRAM = """// Keep the first record per id, sort by ascending numeric id
// (negatives included), and print the result as JSON.
const fs = require('node:fs');

const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(PROGRAM)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(PROGRAM)
    print(PROGRAM)
    print(f"({len(PROGRAM)} characters, written to {path})")


if __name__ == "__main__":
    main()
