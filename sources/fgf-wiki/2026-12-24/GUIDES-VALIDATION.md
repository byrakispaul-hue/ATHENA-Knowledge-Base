# FGF Wiki strategy guide supplement — 2026-12-24

Base commit: 751c077370041c93a49b0f69e1eca9baf731de5e. All 19 EN/FR guide identities and categories match, and both domain exports match the respective all.json entries. Original source dates, source objects, archive SHA and contributor acknowledgments are preserved; the date of the export is not the age of the claims. Source credit includes FGF Wiki, HawkEye, original contributors, and specific guide acknowledgments (Snakebite, Mod Liannin, murpo) where listed.

Curated summaries are historical community references, not verified claims for Server #1130. They distinguish event periods, uncertain odds/price estimates, old component progression, craft energy versus flagship style, changing Season 2 rules, and eligible Home Port repairs from destroyed craft replacement. They preserve AOTA/SOL and Server #1130 policy precedence. No raw image assets were copied out of the archive; no active events, gift codes, spending directives, permissions or bot workflows are changed. Old search keys remain unchanged. The exact original Beacon Fest title is preserved in the source object; the indexed display title was shortened to avoid a question-mark routing limitation.

Validation: 43 datasets, 867 records (+19), 4,645 exact/masked keys. All 4,589 old key entry arrays unchanged. 33 reviewed records intact; zero stale. 6,315 builder checks and 6,315 transport checks, plus 840 focused runtime checks across seven language requests. Max compact shard length: 69,083 characters (75,000 Kite receive ceiling). These are local tests using saved Kite resolver code and mock HTTP; live translation and Discord access are not verified.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-guides.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-guides.cjs /path/to/previous-shards /path/to/local-runtime.json
```
