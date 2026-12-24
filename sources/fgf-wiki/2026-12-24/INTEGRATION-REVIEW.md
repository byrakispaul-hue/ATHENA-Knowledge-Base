# FGF Wiki integration — preliminary comparison and staging review

Date: 2026-12-24. Baseline: ATHENA index v0.63.0, commit `aa97f13670f8366c991512b06bb1ca1e010aa08d`.
Source: FGF Wiki EN/FR export, schema 1.0.0 (see ATTRIBUTION.md).
**No live deployment or replacement of existing ATHENA data.**

## Scope and method

All 15 files in the baseline root index, all 34 canonical extended JSON datasets (excluding routing/index and generated Smart Index shards), and three publication JSON files were fetched successfully (52 files). The provided archive was checked against its manifest. English dataset selected as canonical for the initial review; French retained intact and useful for cross-checking, including French-only extended official-mechanics guides. A normalized, case-insensitive exact-name/title screen searched the existing text and canonical datasets (gift codes only against existing gift-code text and publication data). This is a conservative discovery aid, not semantic deduplication: synonyms, shortened names, alternate spellings and renamed records may be missed; a text match is not proof of factual equivalence. Generated search shards were not independently reviewed.

| Export record group | Total | Exact name/title mentioned | No exact mention found |
|---|---:|---:|---:|
| guides | 19 | 8 | 11 |
| news | 12 | 0 | 12 |
| events | 18 | 18 | 0 |
| champions | 19 | 17 | 2 |
| flagships | 4 | 4 | 0 |
| combatShips | 21 | 19 | 2 |
| crew | 51 | 0 | 51 |
| research.personal | 17 | 14 | 3 |
| research.alliance | 25 | 0 | 25 |
| codex | 45 | 0 | 45 |
| buildings | 19 | 13 | 6 |
| calculators.gvgResearch | 15 | 3 | 12 |
| calculators.combatCraftResearch | 25 | 1 | 24 |
| giftCodes | 75 | 33 | 42 |

## Domain-by-domain disposition

| Export domain | Proposed action |
|---|---|
| guides | Compare against strategy, combat and economy records; distinguish observations, editorial commentary and recommendations. Preserve creator credits at record level. |
| news | Historical archive only, not current announcements. Editorials and leaks must not be presented as confirmed facts. |
| events | All 18 titles mentioned in existing sources; compare mechanics, phases and qualifying rewards, keep server-specific dates and conditions separate. |
| champions | Enrich roster/abilities without overwriting established skill coefficients; 3 entries explicitly unreleased, quarantine as preview. |
| flagships | Four names already present; compare promotion and components, not conflating tiers or equipment slots. |
| combatShips | Merge names and role descriptions cautiously; preserve existing production costs and tier requirements. |
| crew | 51 roster names without exact mention; useful candidate roster, roles and skills; validate translations and names. |
| research | Supplement existing historical personal tables with 17 personal categories/technologies and 25 alliance technologies; avoid treating effects as per-level cost data. |
| codex | 45 topics; existing coverage under other wording likely. Compare claims rather than titles. |
| officialMechanics | 148 rules; retain archive provenance and mark source-transcribed official text, not live verification. FR also has 8 extended guides. |
| buildings | 19 room build-time tables; existing detailed 1–30 costs/production retained. Source has estimated levels, incomplete entries and keys up to 29; validate current/target-level convention first. |
| nexus | Three styles, 10 stages per style. Reconcile with Computing Nexus and Echo Hub distinctions before use. |
| calculators | 15 GvG and 25 Combat Craft research trees, plus champion upgrade table. Strong candidates for deterministic calculations, pending validation of units, prerequisites, level direction and resource definitions. |
| weapons | Compare series and weapon IDs against existing champion-specific weapons; no guesswork between naming schemes. |
| taxonomy | Use as normalization metadata, not gameplay instructions. |
| giftCodes | 42 codes without exact mention in existing gift-code records. Quarantine as candidates; do not notify or mark active automatically. |
| videos | 747 video metadata records: optional reference/search catalog, not factual evidence by itself. No video files included. |

## Material checks, conflicts and safeguards

- Gift codes: all 75 wiki codes have `status: verified`, but no expiry fields in the compared examples. Existing publication records match 33 codes: 6 expired, 4 conflicting and 23 candidates. E.g. S2SupplyDrop expired 2026-09-30; GALAXYTHANKS expired 2026-10-25. Preserve existing status and expiry; only fresh evidence/live redemption can support an active notification.
- T7 research names and reported single-node unlock costs in the Wiki: Warframe (Kinetic), Justicar (Beam), Hermit (Ion); each 43,000,000 Metal, 43,000,000 Water, 34,000,000 Galactic Coins, 10,000 Cosmic Components. Existing ATHENA has T7 per-craft production prices (2,000,000 Metal, 2,000,000 Water, 1,400,000 Galactic Coin), matching shipyard and separate unlock research requirements. These are different quantities; never substitute one for the other. English names and tech costs require live verification; existing T7 tech prerequisite gap is not automatically filled.
- Buildings: Wiki Crew Cabin time key 29 = 148,650 s (~1d 17h 17m), Repair Cabin key 29 = 428,104 s (~4d 22h 55m), consistent to minute precision with existing destination-Lv30 examples. However Repair Cabin 29 is marked estimated and table key semantics require confirmation. Do not mix the wiki's simplified cabin formula (147/126 seconds per level) with the existing historical construction time reduction table without validation.
- Champion upgrade tables in champions and calculators are identical (same EN records). Index only once. The table gives unspecified `cost` by level ranges up to 200; it does not replace existing food/core or star-fragment tables. Confirm what the cost measures before calculation. The unreleased flags mark Steward Aimes, Remy Leander and Ramos Moai as previews, not available roster facts.
- Combat triangle: Wiki matches existing 5% favorable relationship. Neither establishes the complete stacking order or exact overall damage formula.
- Research and Nexus: preserve material distinctions (Cosmic Components vs Computational Components vs Comp Mods). Existing rules that do not know a value remain unknown until mapped and verified. Do not substitute clan-specific data into shared SOL responses.
- EN/FR export contains 537 chunks each; avoid double retrieval of the same translated content. Retain all original files; select EN as default knowledge and use FR as supporting language/source only. RAG lacks taxonomy/video domains, available in modular data.

## Next gated step

1. Produce normalized supplemental records with provenance, source date, language, confidence, applicable scope, canonical IDs and per-record credits.
2. Resolve aliases and evidence conflicts in high-value tables and verify units, prerequisites, level transitions and date/status fields.
3. Build and test a separate Smart Index candidate against existing questions. Keep original knowledge and permission scopes unchanged.
4. Only after review, approve the merge and deploy to Kite; confirm AOTA/SOL role isolation, seven-language behavior and existing calculators. Preserve backups and allow rollback.

This is a screening report, not a fully reconciled factual merge. No existing records, generated indexes, publication files or Kite workflows were changed.
