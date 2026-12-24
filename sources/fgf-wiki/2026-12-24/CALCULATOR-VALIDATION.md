# Historical FGF Wiki calculator transport — 2026-12-24

Additive compact transport (40 research nodes: 15 GvG and 25 Combat Craft). Generated from the existing community-unverified `extended/fgf-wiki-costs.json`; no source data, existing index or numerical claims are replaced. The source export date is a snapshot date, not proof of currency. Values may differ in newer versions.

The calculator totals the listed destination-level rows current+1 through target. It reports only included resources (unlisted does not mean zero). It does not infer prerequisites, discounts, production prices, actual availability, balance changes or current verification on #1130. The output cites HawkEye, original community contributors and the FGF Wiki, with the historical caveat in each of seven languages.

Transport: 14,068 compact characters, 40 nodes; 14,595 interval/language checks against independent original-table summation and 10 focused positive/adversarial tests. Range and corrupt table failures handled without producing numbers. Warframe 0→1 test: 43,000,000 Metal; 43,000,000 Water; 34,000,000 Galactic Coins; 10,000 Cosmic Components, historical research costs only. Local offline validation, not live verification.

Reproduce:
```sh
node scripts/build-fgf-wiki-calculator.cjs
node scripts/test-fgf-wiki-calculator-runtime.cjs
```

This addition is a calculation transport, not new indexed knowledge records. Existing ATHENA workflows and publication are not changed by this PR. 
