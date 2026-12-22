# Smart Index v3

Generated from `extended/index.json`, all public dataset files and the reviewed multilingual `smart-index-v1.json`. Build with `node scripts/build-smart-index-v3.cjs`. GitHub automatically rebuilds after source updates and daily, only if regression tests pass. V2 stays available as a rollback snapshot.

- All 423 current records have an exact record-ID lookup and a source-backed answer or explicitly marked bounded excerpt. Long records retain the full-reference link and verification scope; they are not represented as exhaustive translations.
- Every record supports seven languages via `record <id> lang:en|el|de|it|es|pt|ru`; natural multilingual prefixes (e.g. `τι είναι Energy Core`, `was ist Energy Core`) and unique aliases are recognized. Ambiguous or unsupported questions fall back to the existing AI.
- Reviewed translations are preserved without AI when their source blob SHA is unchanged. For new source-based answers, Kite requests a translation only on demand; validated source text and numerical tokens are preserved, public-only translations are cached per source version and language. Translation failures show the original source with a language notice. Translation is not human verification and is not precomputed for every record.
- Each of 128 shards is bounded below 75,000 characters; GitHub receives a numeric shard identifier, not the question or user data.
- The system has public game data only; it does not verify game activity or live server values on #1130.
