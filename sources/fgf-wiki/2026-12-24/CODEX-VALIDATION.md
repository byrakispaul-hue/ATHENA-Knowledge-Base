# Galactic Codex supplement — 2026-12-24

Base commit: `7c2fb300cc8b6ac5fd50ec12a8f07b8cc4120eb0`. All 45 source topics represented: combat (10), alliance (10), commerce (8), crew/Nexus (7), base development (5), progression (5). EN/FR topic IDs and categories match; this is not independent verification. Raw English topic objects are preserved separately from curated short summaries. Source attribution and licensed archive retained. Export date does not establish the age of individual claims.

Source-qualified summaries explicitly distinguish historical and current evidence. Compared records are pointers, not independent endorsement of every archived claim. Examples: T1–T3 shipyard overview versus T7 records; 17 archived personal research topics versus the larger existing tree; Crew Cabin capacity claim versus existing documented flat construction time reduction; historical timers, tariffs, shop prices and bonus percentages not established as current. Differences may be version-dependent. Local AOTA/SOL and Server #1130 rules take precedence; prohibited attacks on trade deliveries, Trader Guild Hubs and near Ascendancy Shrines are not endorsed. No existing records, fallback routing, governance, workflows or UI were changed. Wiki-qualified exact queries do not replace old lookup routes.

- 42 datasets, 848 records (+45), 4,589 exact/masked keys.
- All 4,454 old key entry arrays unchanged; 33 reviewed records intact, zero stale.
- 6,182 builder checks and 6,182 transport checks; 1,932 focused runtime checks using saved Kite JavaScript and mock HTTP, across seven supported language requests.
- 128 shards; maximum compact JS character length 69,083 (Kite ceiling 75,000).
- Runtime routing checks are local, not live Discord or translation-quality validation.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-codex.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-codex.cjs /path/to/previous-shards /path/to/local-runtime.json
```
