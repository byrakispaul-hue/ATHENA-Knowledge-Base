# FGF Wiki taxonomy validation — 2026-12-24

The authorized noncommercial archive (SHA-256 d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8) supplies seven taxonomy dictionaries and 44 identifiers, identical in EN and FR and both domain and all.json representations. FGF Wiki, HawkEye and original community contributors are credited in every record; original archive retained.

One source-qualified reference record per dictionary: qualityType (7), flagshipGenres (3), starColorType (6), skillSlotType (12), skillIndicatorType (3), weaponDataType (6), skillDataType (7). Literal identifiers, numeric codes and original color metadata preserved as structured fields. Summaries explain what the values represent, not live game stats, battle formulas or current unlock requirements. ENERGY is not assumed to be synonymous with Kinetic. Every record is community-unverified, with no live Server #1130 verification. No general fallback entities or rules added. No gift-code, calendar, feed, calculator, workflow or permission edits.

Validation: 46 datasets, 904 records (+7), 4,763 exact/masked keys. All 4,735 prior key entry arrays unchanged; 33 reviewed records intact, zero stale. 6,574 builder and 6,574 transport checks; 420 focused lookup checks against saved Kite resolver code and mock HTTP across 7 requested languages. Maximum compact shard length 69,083 characters. Live translations and current game version remain unverified.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-taxonomy.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-taxonomy.cjs /path/to/previous-shards /path/to/local-runtime.json
```
