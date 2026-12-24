# Flagship supplement — 2026-12-24

Base commit: `deed3f210a47240fcdba0a8d75771e8ebcd51cd9`. Seven source-qualified comparison records: Gram, Opportunity, Demerzel, Gungnir, promotion blueprint costs, component classification, and component quality. The existing 15 flagship records and 13 component records are untouched. English and French archive domains agree on four ship IDs, six promotion cost rows, five component IDs, and five quality IDs. Localized Opportunity name differs as expected. This is cross-language consistency, not independent or live verification.

Existing source qualifications are respected: the Wiki's Relentless Strike effect and Gungnir's 300-energy interpretation differ from prior community descriptions; the exact effects remain unresolved. The historical 8-day reward is not current availability. The Wiki's generic component labels are not treated as exact slot mappings; the existing sixth red grade at Empowerment +9 is retained. The Wiki's three ship decks, deployment recommendations, starting-energy claim, and broad suit/optimization advice remain in the original archive pending separate claim-level validation. The blueprint table matches the existing community cost example, with 3,300 total from R0 to R6; no universal current cost or game-client verification claimed.

- 39 datasets, 781 records (+7).
- 4,390 exact/masked keys; all 4,362 pre-existing key entry arrays unchanged after parsing. 33 reviewed records intact; zero stale.
- 5,713 builder regression checks and 5,713 transport checks, plus 476 focused saved Kite runtime tests (mocked transport).
- 128 shards, max JS character length 69,083 (Kite ceiling 75,000).
- New aliases deliberately qualified by Wiki; bare flagship names keep original routes. No changes to existing source files, permissions, Discord workflows, UI, governance, publication or fallback routing.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-flagships.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-flagships.cjs /path/to/previous-shards /path/to/local-runtime.json
```

All source-derived data remains community-unverified; source archive and attribution are preserved.
