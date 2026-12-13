# Test results

- First run of `python3 main.py` printed the draft review and wrote
  /output/entry.txt (read back: 117 characters, 20 words).
- Revision: added gate assertions to `main.py` (1-180 characters,
  at most 25 words, no newline, ends with the star rating) and
  sharpened the last clause to "sleeping at a slightly wrong
  angle".
- Final run: printed the review and wrote /output/entry.txt,
  verified by reading the file back.
- Final entry: 128 characters (gate 1-180 PASS), 23 words
  including the star rating (limit 25 PASS), single sentence, no
  newline in the file, closing with ★★☆☆☆. All in-program
  assertions passed.
