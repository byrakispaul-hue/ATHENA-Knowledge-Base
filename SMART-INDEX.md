# Smart Index v2

Generated from `extended/index.json`, its public dataset files and the reviewed multilingual `smart-index-v1.json`. Build with `node scripts/build-smart-index-v2.cjs`. The GitHub workflow rebuilds after published source changes and daily, only after the deterministic tests pass.

- Verified reviewed translations remain valid only while their source blob SHA is unchanged.
- All catalog record IDs are addressable with `record <id>`. Unique record names and aliases support exact lookup and English question prefixes (what is/are, explain, tell me about, information about, guide to, show me); ambiguity is rejected.
- Reference responses reproduce source summaries/selected claims with caveats; long or complex records link to the full record instead of omitting qualifications. The English generated references are not seven-language translations.
- Missing, stale, ambiguous or malformed queries/data fall back to ATHENA's existing AI route. No actual player data or questions are written to GitHub.
- The 64 shards are bounded at 74,000 characters; the runtime only fetches a numeric shard, never the question. Versioned schema: athena-smart-index-2.
- This is not a live Server #1130 lookup or a substitute for in-game verification.
