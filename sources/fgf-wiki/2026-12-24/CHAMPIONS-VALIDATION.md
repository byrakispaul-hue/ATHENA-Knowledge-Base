# Champion supplement — 2026-12-24

Base commit: `eff8b4e9f2acc4db7374e657bcd9f9b743fdc492`. 18 additions: 16 roster entries, one source-discrepancy record (Ramos Moai), one cost-table limitation. EN and FR match 19 identities (IDs, names, codes, styles, unreleased flags); the 16 entries not marked unreleased agree with existing ATHENA energy types. This is cross-language consistency, not live verification. Ground TPS and space SLG names are historical archive labels, not confirmed effects, numerical stats or current unlock requirements.

Killer Bee and Lani Verita have identical TPS and SLG labels in the archive; these lists are not reproduced as reliable skills. Existing Corrosive Swarm (Killer Bee) and Hot Pursuit (Lani) claims remain unchanged. Ramos is marked unreleased/Ion in the export while existing records describe Legendary Beam/Season 2; no overwrite or live availability inference. Steward Aimes and Remy Leander remain in the archive only (unreleased placeholders); Teresa Lopez is absent in this export and remains in ATHENA. The unlabeled level-200 upgrade-cost table is not used as a calculator or to extend the existing Food tables beyond 150. Tier rankings, numerical coefficients, stat recommendations, generic ground guide and formation advice are excluded from active summaries pending separate claim-level validation.

- 40 datasets, 799 indexed records (+18).
- 4,444 exact/masked keys; each of the 4,390 previous key entry arrays unchanged after parsing. 33 reviewed records intact, zero stale.
- 5,839 builder checks and 5,839 transport checks; 882 focused saved Kite runtime tests via mock HTTP.
- 128 shards, max JS character length 69,083 (Kite ceiling 75,000).
- New exact aliases are Wiki-qualified. Ordinary champion, numerical skill, progression and recruitment queries retain the original records. No changes to permissions, Discord workflows, UI, governance, publication or fallback routing.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-champions.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-champions.cjs /path/to/previous-shards /path/to/local-runtime.json
```

All source-derived data remains community-unverified; source archive and attribution are preserved.
