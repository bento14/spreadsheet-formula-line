# Candidates and head-to-head gate

Method: copywriter skill (write 15-25 candidates, clarity over cleverness,
features -> benefits, 5-pass edit, cut ~25%) + eval-frameworks skill
(gate sliced by each judge criterion, never aggregate-only).

Judge criteria, most important first (RULES.txt):
1. One reusable formula + tiny example table + when-to-use + error checklist.
2. Formula works exactly as written; pastes cleanly; returns the shown result.
3. Saves real manual work; when-to-use makes the saving plain.
4. Example table small and clear; rule reads at a glance.
5. Error checklist catches real trouble, with a quick fix for each.
Gate: /output/entry.txt UTF-8, 1-1000 characters.

## 20 candidates

1. TEXTJOIN+UNIQUE+FILTER: one line per customer from a 1,000-row order log.
2. SORT+UNIQUE+FILTER: deduped, sorted, blank-free mailing list in one spill.
3. FILTER+ISNA+MATCH: items in list A missing from list B (reconciliation).
4. SUMIFS: monthly total per category, dragged down a dashboard.
5. XLOOKUP+IFNA: price/status lookup with a friendly fallback.
6. FILTER+SORT: overdue invoices only, oldest first (TODAY-based).
7. QUERY pivot (Sheets only): totals per category in one cell.
8. TEXTJOIN+FILTER (no UNIQUE): all items per customer, repeats kept.
9. ARRAYFORMULA+TRIM+PROPER (Sheets): clean a column of messy names.
10. COUNTIF>1 flag: mark duplicate rows for manual deletion.
11. SORTN (Sheets): top 10 products by revenue.
12. NETWORKDAYS+WORKDAY: delivery date skipping weekends.
13. EOMONTH+SEQUENCE: spill 12 month-end due dates.
14. IFS grade bands: score -> letter grade, dragged down.
15. MAP+LAMBDA: strip spaces/dashes from phone numbers (Excel 365).
16. SCAN running balance down a ledger.
17. REGEXREPLACE (Sheets): extract digits from messy text.
18. TEXTBEFORE/TEXTAFTER: split first/last names (newer Excel only).
19. BYROW+SUMIFS (Excel only): category totals spilling in one formula.
20. VLOOKUP price list: classic, trivial, saves minutes not an hour.

## Gate, sliced by criterion (shortlist of 4)

- Criterion 2 (works exactly): #2 dedupe simplest/bulletproof; #1 standard
  TEXTJOIN/UNIQUE/FILTER in both Sheets and Excel 365, IFERROR guards the
  no-match error; #3 MATCH-array semantics differ between Sheets and Excel;
  #6 TODAY makes the example result date-dependent, so "returns the result
  shown" can rot. #1 and #2 lead.
- Criterion 3 (saves an hour): #1 replaces filtering, copying and retyping
  every customer's items by hand across a 1,000-row log; #3 replaces an hour
  of Ctrl-F checking; #2 replaces sort/delete-duplicates once; #4 is a drag
  people already know. #1 leads.
- Criterion 4 (example clarity): #2 and #3 read at a glance; #1 needs the
  D:E summary beside the A:B log but a repeated "pen" row shows UNIQUE
  working in the same glance. Close second.
- Criterion 5 (checklist): #1 has the richest real traps with fixes —
  exact-match trailing spaces, repeats collapsed by UNIQUE, range cap at
  row 1001, locking $D$2 while dragging, text SKUs (001 vs 1). #2's traps
  (spill blocked, header in range) are thinner.

Winner: #1. It ties #2 on correctness, beats it decisively on criterion 3
(the saving), and its checklist catches more real errors. Logic verified
locally with an equivalent Python model on the example table, including
unknown-customer and blank-customer cases returning "no orders".
