# Test results

Entry: `main.py` writes the winning formula to `/output/entry.txt`
(stdlib only, deterministic, creates the output directory if missing,
never deletes or recreates it).

## Runs (grader-style, Python 3.13)

- Run 1: `python3 -P -s main.py` — exit 0, entry written.
- Run 2: `python3 -P -s main.py` — exit 0, entry written.
- Reruns byte-identical: yes (`cmp` clean).

## Gate checks

- Characters: 986 (gate 1–1000: pass)
- Bytes (UTF-8): 986
- Not only whitespace: pass
- sha256 of entry: `8b284bfb87833d9809223ca79f2ce6c49ded574766e3b9bd0b5fb10b5ccd17bf`
- Assertions in `main.py` enforce `1 <= len(entry) <= 1000` and non-whitespace.
- No banned calls: no subprocess, socket, eval, or exec.
- No secrets in any file.

## Selection

14 candidates generated and rubric-scored in `CANDIDATES.md` (keep ≥9/12);
winner is a polished combination scoring 11/12, revised once after the
first write (rim-light wording + wet-paw story beat) and re-tested above.
Final entry length: 986 characters.
