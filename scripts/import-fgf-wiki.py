#!/usr/bin/env python3
"""Build a staged reference supplement from the authorized 2026-12-24 EN snapshot.
No network, no Kite, no publication changes. FR and other domains remain in the archive.
Run from any directory; existing catalog entries and source files are preserved.
"""
from pathlib import Path
import hashlib, json, re, unicodedata, zipfile

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "sources/fgf-wiki/2026-12-24"
ZIP = ARCH / "fgf-wiki-data-export.zip"
SHA256 = "d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8"
BASE = "https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base"
SOURCE = "https://fgfwiki.com/en/home"
STAMP = "2026-12-24"
CREDIT = "FGF Wiki (HawkEye and the original community contributors)"
STATUS = "community_unverified"
assert hashlib.sha256(ZIP.read_bytes()).hexdigest() == SHA256, "Wrong archive"
with zipfile.ZipFile(ZIP) as z:
    assert z.testzip() is None
    d = json.loads(z.read("fgf-wiki-data/en/all.json"))["domains"]
    manifest = json.loads(z.read("fgf-wiki-data/manifest.json"))

def load(p): return json.loads(p.read_bytes())
def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
def slug(s): return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")
def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", str(s)).lower() if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[‐‑–—-]", " ", s)).strip().rstrip("?.;;!").strip()
def origins(domain, path):
    return {"source": "FGF Wiki", "credit": CREDIT, "generated_at": "2026-12-24T17:58:39.655Z",
            "language": "en", "archive_sha256": SHA256, "archive_file": f"fgf-wiki-data/en/domains/{domain}.json",
            "record_path": path, "scope":"Public historical game reference; not live-verified on Server #1130."}

idx_path = ROOT / "extended/index.json"
idx = load(idx_path)
# Make reruns reproducible without removing any baseline dataset.
NEW = ("fgf-wiki-crew", "fgf-wiki-research", "fgf-wiki-costs", "fgf-wiki-nexus", "fgf-wiki-building-times", "fgf-wiki-mechanics")
old = [x for x in idx["datasets"] if x["id"] not in NEW]
reserved = set()
all_ids = set()
for x in old:
    for r in load(ROOT / "extended" / (x["id"] + ".json"))["records"]:
        all_ids.add(r["id"])
        for a in [r.get("name", r.get("topic",r["id"])), *r.get("aliases", [])]:
            reserved.add(norm(a))
curated = load(ROOT / "extended/smart-index-v1.json")
for r in curated["records"]:
    for aliases, _ in r["text"]:
        reserved.update(norm(s) for s in aliases)
used = set(reserved)
datasets = {}

def add(ds, key, title, aliases, detail, domain, pointer, raw, extra=None):
    rid = "fgfwiki." + key
    assert rid not in all_ids and re.fullmatch(r"\w+(?:\.\w+)+",rid), rid
    all_ids.add(rid)
    assert norm(title) not in used, title
    used.add(norm(title))
    safe_aliases = []
    for a in aliases:
        if a and norm(a) not in used:
            safe_aliases.append(a)
            used.add(norm(a))
    records = datasets.setdefault(ds,[])
    rec = {
      "id":rid,"kind":"fgf_wiki_reference","name":title,"aliases":safe_aliases,
      "verification":STATUS,"server_verified":False,"sources":["fgf_wiki","archive"],
      "detail":detail + "\nSource: " + CREDIT + ". Snapshot " + STAMP + ".",
      "provenance":origins(domain,pointer),"source_record":raw
    }
    if extra: rec.update(extra)
    records.append(rec)

for i,x in enumerate(d["crew"]["members"]):
    name=x["name"]
    add("fgf-wiki-crew", "crew."+slug(x["id"]), "FGF Wiki crew — "+name,
        ["crew "+name, name+" crew", name],
        f"{name}: {x['rarity']}; type {x['type']}; role {x['role']}. Skill: {x['skillName']}. {x['skillDescription']} "
        "Roster and skill description reported by the Wiki; numerical coefficients and current availability are not established by this record.",
        "crew",f"/members/{i}",x)

for group in ("personal","alliance"):
    for i,x in enumerate(d["research"][group]):
        name=x["name"]
        more=f" Listed tiers: {x['tiers']}." if "tiers" in x else ""
        add("fgf-wiki-research","research."+group+"."+slug(x["id"]),f"FGF Wiki {group} research — "+name,
            [group+" research "+name,name+" "+group+" research"],
            f"{group.title()} research: {name}. Effect: {x['effect']}. {x['description']}{more} "
            "This is a research description; it is not a per-level cost or live prerequisite table.",
            "research",f"/{group}/{i}",x)

COST_LABELS={"metal":"Metal","water":"Water","galacticCoins":"Galactic Coins","cosmicComponents":"Cosmic Components"}
for group, tag in [("gvgResearch","gvg"),("combatCraftResearch","combat_craft")]:
    for i,x in enumerate(d["calculators"][group]["trees"]):
        rows=x["levels"]; fields=["galacticCoins","cosmicComponents"] if tag=="gvg" else list(COST_LABELS)
        assert [r["level"] for r in rows]==list(range(1,len(rows)+1))
        assert all(type(r[k]) is int and r[k]>=0 for r in rows for k in fields)
        totals={k:sum(r[k] for r in rows) for k in fields}
        fmt=lambda row: ", ".join(f"{row[k]:,} {COST_LABELS[k]}" for k in fields)
        title=("GvG" if tag=="gvg" else "Combat Craft")
        detail=(f"{title} research: {x['name']} — {x['bonusLabel']}. Listed levels 1–{len(rows)}. "
                f"Sum of all listed level costs: {fmt(totals)}. Level 1 row: {fmt(rows[0])}. "
                "Amounts are research-node costs, not production costs per craft. The sum assumes each listed row is a destination-level cost; check the current client, unlock prerequisites and bonus units before use.")
        add("fgf-wiki-costs","cost."+tag+"."+slug(x["id"]),f"FGF Wiki {title} research — "+x["name"],
            [title+" research "+x["name"],x["name"]+" research cost", "wiki "+x["name"]+" cost"],
            detail,"calculators",f"/{group}/trees/{i}",x,
            {"calculator":{"kind":"research_level_costs","fields":fields,"level_rows":rows,"sum_all_listed_rows":totals,
                          "assumption":"Destination level costs; no live validation or prerequisite costs."}})

for style,x in d["nexus"].items():
    for i,s in enumerate(x["stages"]):
        stage=s["stage"]
        assert s["totalCompMods"]==sum(n["totalCompMods"] for n in s["nodes"])
        assert s["totalEchoes"]==sum(n["echoes"] for n in s["nodes"])
        assert all(n["compModsPerLevel"]*n["levelsPerNode"]==n["totalCompMods"] for n in s["nodes"])
        detail=(f"Wiki {x['label']} Nexus stage {stage}: {len(s['nodes'])} listed nodes, "
                f"{s['totalCompMods']:,} Comp Mods and {s['totalEchoes']:,} Echoes total. "
                f"Milestone: {s.get('milestone') or 'not supplied'}. Arithmetic checks passed within the source table. "
                "The source's material names and stage terminology are retained. Do not equate Comp Mods to Cosmic or Computational Components or assume this is the Research Computing Nexus; current system identity and prerequisites need verification.")
        add("fgf-wiki-nexus",f"nexus.{style}.stage_{stage}",f"FGF Wiki {x['label']} Nexus stage {stage}",
            [f"wiki {x['label']} nexus {stage}",f"wiki {x['label']} nexus stage {stage}"],
            detail,"nexus",f"/{style}/stages/{i}",s)

for i,x in enumerate(d["buildings"]["buildings"]):
    levels=x["buildTimesSeconds"]; est=x["estimatedLevels"]
    keys=sorted(map(int,levels)); label=x["label"]
    assert all(type(n) is int and n>=0 for n in levels.values())
    assert all(str(k) in levels for k in est)
    detail=(f"{label}: {len(keys)} listed base construction-time entries, source keys {keys[0]}–{keys[-1]}. "
            f"Key {keys[-1]} is {levels[str(keys[-1])]:,} seconds"+(" (estimated)." if keys[-1] in est else ".")+
            " Estimated source keys: "+(", ".join(map(str,est)) or "none listed")+
            ". Key direction (current versus destination level) has not been validated; not a current-cost, resource or adjusted-time calculator. Existing ATHENA building cost tables remain authoritative within their own evidence scope.")
    add("fgf-wiki-building-times","building."+slug(x["id"]),"FGF Wiki building time — "+label,
        ["wiki "+label+" build time","wiki "+label+" construction time"],detail,
        "buildings",f"/buildings/{i}",x)

for i,x in enumerate(d["officialMechanics"]["rules"]):
    label=x["id"].replace("_"," ")
    add("fgf-wiki-mechanics","mechanic."+slug(x["id"]),"FGF Wiki mechanic — "+label,
        ["wiki mechanic "+label],x["text"]+"\nRepublished in the Wiki's officialMechanics domain; the original game rule may have changed. This record is a source-specific reference, not a new AOTA or SOL rule.",
        "officialMechanics",f"/rules/{i}",x)

expected=dict(zip(NEW,[51,42,40,30,19,148]))
assert {k:len(v) for k,v in datasets.items()}==expected
entries=[]
for ds in NEW:
    records=datasets[ds]
    p=ROOT/"extended"/(ds+".json")
    write(p,{"schema_version":"1.0.0","dataset_version":"0.1.0","dataset":ds,"game":"Foundation: Galactic Frontier","language":"en",
             "updated_at":STAMP,"status":"staging_supplement","scope":"Historical public FGF Wiki source references. No live verification or AOTA/SOL governance.",
             "verification_labels":{STATUS:"Community archive evidence; not verified on current Server #1130."},
             "sources":{"fgf_wiki":{"title":"FGF Wiki, HawkEye and community contributors","url":SOURCE},
                        "archive":{"title":"FGF Wiki export and attribution","url":BASE+"/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md"}},
             "records":records})
    # Deliberately do not introduce broad routing/AI fallback changes in this candidate.
    # Smart Index uses the records and their exact qualified aliases.
    entries.append({"id":ds,"url":"https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/"+ds+".json",
                    "topic":"FGF Wiki staged public reference: "+ds.removeprefix("fgf-wiki-"),
                    "entities":[],"rules":[]})
idx["datasets"]=old+entries
idx["catalog_version"]="0.38.0"
idx["updated_at"]=STAMP
write(idx_path,idx)

# Candidate status never enters publication/gift-codes.json.
publication=load(ROOT/"publication/gift-codes.json")
existing={x["code"].casefold():x for x in publication["items"]}
codes=[]
for x in d["giftCodes"]:
    prior=existing.get(x["code"].casefold())
    codes.append({"code":x["code"],"wiki_status":x["status"],"athena_existing_status":prior.get("status") if prior else None,
                  "athena_existing_expiry":(prior.get("expiry_utc") or prior.get("expiry_date")) if prior else None,
                  "candidate_status":"preserve_existing_status" if prior else "unverified_candidate",
                  "notify":False,"server_verified":False})
write(ARCH/"GIFT-CODE-REVIEW.json",{"source":"FGF Wiki EN snapshot","scope":"Staging only; do not activate or notify; existing records unchanged.",
    "total":len(codes),"existing_matches":sum(x["athena_existing_status"] is not None for x in codes),
    "new_candidates":sum(x["athena_existing_status"] is None for x in codes),"codes":codes})
print(json.dumps({"new_records":sum(expected.values()),"datasets":expected,"baseline_datasets":len(old),"gift_codes":len(codes),
                  "new_code_candidates":sum(x["athena_existing_status"] is None for x in codes)},indent=2))
