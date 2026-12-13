# Test results

- `python3 main.py` prints the review and writes /output/entry.txt.
- Entry: 119 characters (gate 1-180 PASS), 21 words including the star
  rating (limit 25 PASS), single sentence closing with ★★☆☆☆.
- Kit verification: sha256 of local kit.json equals the server
  /kit?format=json copy (d497ae85...).
