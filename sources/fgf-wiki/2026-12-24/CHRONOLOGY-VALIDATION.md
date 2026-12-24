# Historical FGF Wiki events and news — 2026-12-24

Base commit: 25d7355a4f7ccaf1a4d8ed665a83897c44f4825c. 18 archived events and 12 news items; IDs match the respective EN/FR domains, and domain exports match all.json. Original titles, source publication dates where available, credits, archive digest and record pointers retained. The authorized ZIP remains the original source; full raw news articles are not duplicated in the new dataset.

Every record explicitly marks the content historical, with current status not verified, and calendar/feed publication disabled. Neither dataset is included in general fallback entity/rule routing. The old United Frontline status is not a present-day status; historic migration windows and seasonal previews are not new announcements. Editorials are attributed opinions, not verified claims; previews and leaks are not confirmed releases. AOTA/SOL and Server #1130 rules take precedence. No live event calendar, feed, gift codes, workflow or permissions have been modified.

Validation: 45 datasets, 897 records (+30); 4,735 exact/masked keys. All 4,645 old key entry arrays unchanged. 33 reviewed records intact, zero stale. 6,525 builder and 6,525 transport checks; 1,330 focused runtime checks across seven language requests, using saved Kite resolver code and mock HTTP. Maximum compact shard length 69,083 characters (75,000 Kite receive ceiling). Local tests do not establish live translation quality or live server status.

Reproduce:
```sh
python3 scripts/import-fgf-wiki-chronology.py
node scripts/build-smart-index-v3.cjs
node scripts/test-fgf-wiki-chronology.cjs /path/to/previous-shards /path/to/local-runtime.json
```
