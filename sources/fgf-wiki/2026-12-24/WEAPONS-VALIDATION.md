# Weapons supplement — 2026-12-24

Base commit: `969575172b4271260f894653bb1cf3f0e1e858f4`. Four source-qualified records: three weapon-frame series covering 13 distinct frame IDs and tier labels; one catalogue of the three named firearm EXP modules. EN/FR copies agree on frame IDs and tier tags, module IDs, names and sizes. These are historical source labels and may reflect earlier game versions; the export date does not demonstrate when the individual claims were last updated. Differences from other sources can be due to game-version changes rather than source errors. They are not independent or live verification.

The eight existing Champion Weapons records, progression/compatibility records, and flagship equipment records are unchanged. No mapping between generic frames and named live weapons is inferred, and no numerical EXP, damage, compatibility, costs, price, new availability or drop rate is claimed. Exact frame lookup returns the containing series; individual frames are not artificially counted as separate indexed records.

- 41 datasets, 803 records (+4).
- 4,454 exact/masked keys; each of the 4,444 prior key entry arrays unchanged after parsing. 33 reviewed records intact; zero stale.
- 5,867 builder checks and 5,867 transport checks; 420 focused saved Kite runtime tests via mock HTTP (includes all 13 frame aliases and invalid frame rejection).
- 128 shards, max JS character length 69,083 (Kite ceiling 75,000).
- New exact aliases are Wiki-qualified. No changes to permissions, Discord workflows, UI, governance, publication or fallback routing.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-weapons.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-weapons.cjs /path/to/previous-shards /path/to/local-runtime.json
```

All source-derived data remains community-unverified; source archive and attribution are preserved.
