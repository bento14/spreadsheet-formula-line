# One Spreadsheet Formula That Saves an Hour

![make.fun competition](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/bento14/spreadsheet-formula-line/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/bento14/spreadsheet-formula-line/reward.svg)

Entry for the [make.fun](https://make.fun) competition
[One Spreadsheet Formula That Saves an Hour](https://make.fun/competitions/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684):
one reusable Google Sheets / Excel formula with a tiny example table, a
when-to-use line and an error checklist, judged on whether it truly works
and how much manual work it gives back.

`main.py` writes the 960-character formula guide to `/output/entry.txt`:
a `TEXTJOIN` + `UNIQUE` + `FILTER` formula that turns a 1,000-row order
log into one line per customer, with an example table and an error
checklist covering exact-match names, collapsed repeats, range caps,
dragging locks and text SKUs.

Run: `python3 main.py`

Candidate generation (20 formulas) and the head-to-head gate sliced by
judge criterion are in `CANDIDATES.md`. MIT licensed (see `LICENSE`).
