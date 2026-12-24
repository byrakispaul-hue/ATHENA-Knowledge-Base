# Historical gift-code archive validation — 2026-12-24

The authorized FGF Wiki export (SHA-256 d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8) contains 75 unique gift-code records. EN and FR domain files and combined all.json representations are identical. All have the archive label verified, which does not establish current validity. Two have explicit past expiry dates (NEWFRONTIER: 2026-06-26T23:59:00Z; HERPOWER: 2026-04-08T11:59:00Z). The original archive is retained and FGF Wiki/HawkEye/community contributors credited.

Compared read-only with the repository's existing publication/gift-codes.json, snapshot date 2026-12-21, 49 items, Git blob 35202db22e4914aaa69517d9e7f72728d2b934ba. Of the archive's 75: 33 matches (23 candidate, 6 expired, 4 conflicting); 42 not listed, including NEWFRONTIER with its explicit past expiry. No publication item has been changed. The original staging review is preserved. The comparison date is explicit, never assumed current. All 75 archived code records plus one overview are source-qualified historical lookups; every record has archive_only true, publish false, notify false, redemption_recommended false, current_status not_verified, server_verified false. No bare code or current gift-code alias added, no general fallback entities or rules added. Preserve exact code case in the untranslated URL tail; other domains keep previous behavior.

No redemption attempts, live code validity checks, new notifications, or changes to the existing Gift Codes service, automatic updater, permissions, workflows, calendars or feeds. Historical lookups cannot be used to activate a code. Refer to the existing Gift Codes service for current information.

Validation: 48 datasets, 1,037 records (+76), 5,101 keys. All 4,871 previous key entry arrays unchanged; 33 reviewed records intact, zero stale. 7,505 builder and 7,505 transport checks; 4,326 focused resolver checks using saved Kite runtime; 1,444 direct/cache/fallback mock renderer checks. Exact original code spelling preserved in the answer tail and repository identity hidden. Max compact shard 72,758 characters (builder threshold 74,000; runtime 75,000). Future growth should re-evaluate shard capacity before importing additional large datasets. Live translation and code validity are unverified.

Reproduce against the exact captured publication snapshot (do not substitute an updated snapshot without reviewing comparisons):
```sh
python3 scripts/import-fgf-wiki-gifts.py /path/to/captured/publication/gift-codes.json
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-gifts.cjs /path/to/previous-shards /path/to/local-runtime.json /path/to/local-renderer-code.json
```
The last renderer file is local-only; no workflow code/configuration or private data is uploaded.
