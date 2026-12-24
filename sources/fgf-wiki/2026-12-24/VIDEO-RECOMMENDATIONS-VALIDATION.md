# Automatic related video recommendations

The same original 206 candidate FGF videos remain in the explicit archive menu. An optional appendix now connects selected ordinary Smart Index answers to one or two relevant archived Mirandus Plays videos, using a manually inspected title-to-record mapping. The links, titles and selection provenance come from the already supplied filtered catalog. No video playback, transcript access or current availability/content verification was performed. These are supplementary media, not sources of verified mechanics. No link is generated from AI text. No gift-code, historical news, taxonomy, explicit video directory, channel/panel, permission, automation or Kite workflow was changed. Non-Smart-Index fallback answers are outside this release.

The appendix is added after the complete existing reference answer; reviewed answers retain their original localized evidence footer at runtime. Original titles and reference-route URL-tail captions are preserved in English. Reviewed-route captions are localized in seven languages. To protect the existing text budget and transport limit, each record gets one or two videos only if all of its aliases can fit, otherwise it gets none. Stand Down was omitted because a shard is near its size limit.

Validation: 48 datasets, 1037 records, 5101 exact/masked keys, 33 reviewed, zero stale; all base index metadata unchanged. Builder and transport: 7505 checks each. Exact baseline comparison of 5568 route entries verified only 412 entries have a recommendation appendix (70 records, 56 distinct candidate videos). 824 resolver comparisons and 980 mocked direct/translation/fallback render checks passed; max rendered body 1687 chars, compact shard max 73901 chars under the existing 74000 builder/75000 runtime limits. No original answer text, URLs, IDs or route precedence changed. Live Discord verification pending. No new AI call, additional HTTP fetch or playback is added per recommendation; existing translation cache may refresh once for changed source text.

Reproduce:
```sh
node scripts/build-smart-index-v3.cjs
node scripts/test-video-recommendations.cjs /path/to/prior-shards /path/to/local-runtime.json /path/to/local-renderer-code.json
```
The runtime and renderer source snapshots are local test inputs only; no private workflow code is published.
