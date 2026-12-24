# FGF Wiki video catalog validation — 2026-12-24

The authorized EN/FR export (SHA-256 d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8) contains identical creator-wide video metadata: 747 unique YouTube IDs, titles, UTC publication timestamps and watch URLs. All source entries are preserved exactly in videos/catalog.json with additional classification metadata. Credit: Mirandus Plays (video creator); FGF Wiki (HawkEye and original community contributors) for the catalog. No audiovisual files, transcripts or video contents were fetched or reproduced.

The inspected FGF-era sequence spans source indices 0–208 (2025-10-20 through 2026-12-20). Exclude one explicit Windrose title and two ambiguous titles (A Reaction To BETA SURPRISE!, How Am I Doing and Hangout Session!). No older entry explicitly names FGF. From the 747 entries, 206 are title/context FGF candidates, 38 labeled Deleted video, 501 other/uncertain game, and 2 ambiguous FGF-era titles. The 541 exclusions remain archive-only, never included in the FGF topic pages. Title/context classification is not verification of the contents or current availability.

The directory includes eleven overlapping topic lists and a README index, with original title, date and source URL. Twelve short Smart Index records link to those topic lists rather than indexing all 747 individual videos. Links and source dates are archival, not guaranteed active; videos are not verified tutorials, and their titles are not evidence of live game mechanics. No auto-posting or access permission changes. Existing calculators, workflows, feeds, calendars and gift codes remain unchanged. No general fallback entities or rules added.

Validation: 47 datasets, 916 records (+12), 4,841 exact/masked keys. All 4,763 previous key entry arrays unchanged; 33 reviewed records intact, zero stale. 6,658 builder and 6,658 transport checks; 1,120 focused runtime checks using saved Kite resolver code and mock HTTP across seven language requests. Maximum compact shard length 70,387 characters. Every selected ID is present in at least one topic and each topic has exactly its declared IDs. Live translation and YouTube availability have not been tested.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-videos.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-videos.cjs /path/to/previous-shards /path/to/local-runtime.json
```
