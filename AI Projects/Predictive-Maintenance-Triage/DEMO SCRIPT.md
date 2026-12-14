# Three-minute walkthrough

1. Show the eight alerts and expected states in data/motors.json.
2. Run python3 triage.py --evaluate. Compare A04 where a high reading by itself would generate a draft despite zero stock.
3. Run python3 triage.py. Show A01’s recent readings, H01, K01, proposed review and supervisor approval. Contrast A02’s existing order and A05’s absent history.
4. Run python3 -B -m unittest discover -s tests -v. Close by identifying what the demo measures: correct fixture routing. Real-world evaluation would need representative data, validated thresholds and explicit operating authority.
