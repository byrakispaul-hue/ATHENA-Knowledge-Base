# Combat craft supplement — 2026-12-24

Base: `44362860ebf783c20caf02d175daf0043cd81740`. Adds 21 standard craft identities, 7 each for BEAM, ION and KINETIC (T1–T7). All names, internal names, energy styles, tiers, variant flags and stable IDs agree between the English and French archive domains. Cross-language agreement is not independent verification. Raw source records and archive attribution remain intact. Qualitative promotional descriptions are not presented as verified mechanics, numeric stats, current unlock prerequisites or actual production costs. The T7 research cost records stay separate.

- 38 datasets, 774 indexed records (753 prior + 21).
- 4,362 exact/masked keys; each of the 4,158 previous key entries is byte-equivalent after JSON parsing. 33 reviewed records preserved, 0 stale.
- 5,664 index regression checks and 5,664 transport regression checks passed.
- 3,408 focused tests against the saved Kite gate and both resolver variants using local mocked HTTP responses, including each new qualified alias and record ID in seven requested languages, old T7 research queries and ambiguous bare names.
- 128 shards; maximum compact UTF-8 JS character length 68,061 (Kite limit 75,000).
- No changes to governance, role permissions, existing datasets, gift-code publication, calculators, or broad fallback routing. No additional AI calls on existing paths. On-demand translation is not live-verified by these offline tests.

Run:
```sh
python3 scripts/import-fgf-wiki-combat-ships.py
node scripts/build-smart-index-v3.cjs
# For focused comparison: provide the baseline shard directory and locally saved Kite runtime
node scripts/test-fgf-wiki-combat-ships.cjs /path/to/baseline-shards /path/to/local-runtime.json
```
Only qualified names and distinctive multiword names are new exact lookup routes. Single-word generic titles are intentionally not registered bare; e.g., use "Warframe combat craft" and "Warframe research cost" separately. Evidence is historical, not live-verified on Server #1130.
