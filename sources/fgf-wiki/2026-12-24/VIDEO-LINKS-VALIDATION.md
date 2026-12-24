# Direct YouTube links — privacy-preserving repair

The live AOTA screenshot showed an empty Sources line because the pre-existing public-text filter intentionally removes repository-owner GitHub URLs. The user chose direct YouTube links while retaining this privacy protection. No Kite flow, permission or private URL filter has been changed.

All 206 candidate FGF videos remain accessible through eleven topical searches and additional pages of at most five entries per page. The directory includes two initial direct links and exact search commands; each page includes the next page command where applicable. Original title, date and YouTube URL are preserved verbatim in the untranslated URL tail; descriptions and warnings continue to use normal language handling. The full archival catalog and topic files are unchanged. Only the dedicated video dataset has special source rendering; exact validated YouTube watch URLs from the existing metadata are accepted. No video playback, audio, transcript or availability checking was performed.

Validation: 47 datasets, 961 records (+45 video continuation pages), 4,871 keys. 6,973 builder and 6,973 transport checks. Every previous non-video key entry array is identical; all 78 prior video route entries retained. 3,920 focused resolver checks using saved runtime code. Read-only inspection verified identical localization and readability code in both public channels and all three private rendering blocks (five pairs). Using one identical pair in mock runtime, 1,083 direct/cached/fallback render checks passed over seven requested languages: exact YouTube links and search commands survive, no GitHub identity exposed. All 206 candidate video IDs covered, excluded entries never offered. Maximum rendered text 1,362 characters; maximum compact shard 70,741 characters. Live translations and link availability remain to be tested.

Reproduce (after the original video catalog import):
```sh
python3 scripts/import-fgf-wiki-video-links.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-video-links.cjs /path/to/previous-shards /path/to/local-runtime.json /path/to/local-renderer-code.json
```
The last renderer-code file is local-only; no workflow code or configuration is uploaded to the repository.
