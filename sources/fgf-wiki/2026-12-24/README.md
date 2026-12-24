# Foundation: Galactic Frontier Wiki — Community AI Data Export

Schema version: `1.0.0`
Generated at: `2026-12-24T17:58:39.655Z`
Languages included: `en, fr`

---

## English

### Contents

```
fgf-wiki-data/
├── README.md
├── manifest.json                 # Schema version, counts, SHA-256 checksums
└── <lang>/                       # One folder per exported language (en, fr)
    ├── all.json                  # Single monolithic JSON containing all 17 domains
    ├── rag-chunks.jsonl          # One self-contained JSON document per line for RAG / vector DBs
    └── domains/                  # 17 modular domain files
        ├── guides.json
        ├── news.json
        ├── events.json
        ├── champions.json
        ├── flagships.json
        ├── combatShips.json
        ├── crew.json
        ├── research.json
        ├── codex.json
        ├── officialMechanics.json
        ├── buildings.json
        ├── nexus.json
        ├── calculators.json
        ├── weapons.json
        ├── taxonomy.json
        ├── giftCodes.json
        └── videos.json
```

### Key Dataset Counts (en)

| Domain | Count |
| :--- | ---: |
| Strategy Guides | 19 |
| News & Announcements | 12 |
| Events | 18 |
| Champions (incl. 3 unreleased) | 19 |
| Flagships | 4 |
| Meta Ship Decks | 3 |
| Ground Teams | 3 |
| Combat Ships | 21 |
| Crew Members | 51 |
| Personal Technologies | 17 |
| Alliance Technologies | 25 |
| Codex Topics | 45 |
| Official Mechanics Rules | 148 |
| Mother Ship Buildings | 19 |
| GvG Research Trees | 15 |
| Combat Craft Research Trees | 25 |
| Gift Codes | 75 |
| Mirandus Plays Videos | 747 |

### Quick Integration

- **RAG / Vector DBs**: Load `<lang>/rag-chunks.jsonl`. Each line matches `{ id, lang, domain, category, title, text, metadata }`.
- **Custom GPT / Gemini Gems / Claude Projects**: Upload `<lang>/all.json` or the domain files you need.
- **Discord Bots / MCP Servers**: Query `<lang>/domains/*.json` directly for deterministic lookups (build times, GvG/Combat Craft costs, champion upgrade costs, crew roles, combat triangle).

### Known Limitations

- Exact server-side encrypted game balance tables (drop rates, unextracted hero stats) are not included.
- Dynamic Firestore community data (user comments, votes, evolution threads, live user-submitted codes) is not included.
- No private keys, Firebase credentials, or admin email addresses are included.
- `officialMechanics.extendedGuides` is only present in `fr/` (root editorial sheets from the original repo).

---

## Français

### Contenu

Ce pack compile les 17 domaines de connaissances du wiki **Foundation: Galactic Frontier** avec toutes les clés de traduction résolues et les balises de mise en forme React nettoyées.

- `<lang>/all.json` : fichier monolithique complet.
- `<lang>/rag-chunks.jsonl` : chunks autonomes au format JSONL prêts pour l'indexation vectorielle (RAG).
- `<lang>/domains/*.json` : 17 fichiers découpés par domaine métier.
- `manifest.json` : métadonnées, compteurs par domaine et empreintes SHA-256 de chaque fichier.

### Limites connues

- Les tables chiffrées internes du jeu (non présentes dans le dépôt) ne figurent pas dans l'archive.
- Les données dynamiques Firestore (commentaires, votes, évolutions communautaires, codes soumis en direct) ne sont pas incluses.
- Aucun secret, identifiant Firebase ni adresse email d'administration n'est exporté.
