"""One Spreadsheet Formula That Saves an Hour — make.fun entry.

Writes the formula guide to /output/entry.txt (1-1000 chars):
one reusable Sheets / Excel 365 formula, a tiny example table,
a when-to-use line and an error checklist.
"""
import os

ENTRY = """One line per customer from a 1,000-row order log (Sheets / Excel 365)

Formula (paste in E2, drag down beside your customer list in D):
=IFERROR(TEXTJOIN(", ",TRUE,UNIQUE(FILTER($B$2:$B$1001,($A$2:$A$1001=$D2)*($A$2:$A$1001<>"")))),"no orders")

Example - A:B is the log, D:E the summary:
Customer | Item    D -> E
Ana | pen          Ana -> pen, ruler
Ben | mug          Ben -> mug
Ana | ruler
Ana | pen

When to use: turning a long order log into one line per customer for invoices or emails - one paste and one drag instead of an hour filtering, copying and retyping each name's items by hand.

Error checklist:
- "no orders" = name unmatched: fix spelling/trailing spaces (TRIM column A).
- Repeats collapse (pen twice shows once): delete UNIQUE(...) to keep them.
- Orders past row 1001 are ignored: extend both $ ranges together.
- Don't lock $D$2 when dragging, or every row repeats customer one.
- Text SKUs join as typed; 001 and 1 are different items."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
