#!/usr/bin/env python3
"""Import the 21 standard combat craft identities from the authorized historical Wiki archive.
Does not assert live availability, stats, craft costs, or unlock prerequisites.
Regenerate the Smart Index separately; no network or Kite changes.
"""
from pathlib import Path
import hashlib, json, zipfile, re
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'sources/fgf-wiki/2026-12-24/fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-combat-ships'
DATE='2026-12-24'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
RAW='https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    en=json.loads(z.read('fgf-wiki-data/en/domains/combatShips.json'))['ships']
    fr=json.loads(z.read('fgf-wiki-data/fr/domains/combatShips.json'))['ships']
    for lang in ('en','fr'):
        all_ships=json.loads(z.read(f'fgf-wiki-data/{lang}/all.json'))['domains']['combatShips']['ships']
        assert all_ships==(en if lang=='en' else fr)
assert len(en)==len(fr)==21
fields=('id','name','internalName','style','tier','isVariant')
assert [{k:r[k] for k in fields} for r in en]==[{k:r[k] for k in fields} for r in fr]
assert len({r['id'] for r in en})==21
assert len({r['name'].casefold() for r in en})==21
assert Counter((r['style'],r['tier']) for r in en)==Counter((s,f'T{n}') for s in ('BEAM','ION','KINETIC') for n in range(1,8))
assert all(r['isVariant'] is False for r in en)
def read(p): return json.loads(p.read_bytes())
def write(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
idxp=ROOT/'extended/index.json'
idx=read(idxp)
old=[d for d in idx['datasets'] if d['id']!=DS]
existing_ids={r['id'] for d in old for r in read(ROOT/'extended'/(d['id']+'.json'))['records']}
records=[]
for i,x in enumerate(en):
    name,style,tier=x['name'],x['style'],x['tier']
    rid='fgfwiki.combat_ship.'+re.sub(r'[^a-z0-9]+','_',x['id'].lower())
    assert rid not in existing_ids
    aliases=[
        f'combat craft {name}', f'{name} combat craft',
        f'{tier} {style} combat craft',f'{style} {tier} combat craft',
        f'σκάφος {name}',
        f'Kampfschiff {name}', f'nave {name}', f'nave de combate {name}', f'корабль {name}'
    ]
    # Only distinctive multiword names get bare-name aliases. Common single words
    # (including Warframe, a different game) require a combat-craft qualifier.
    if ' ' in name and name!='Double-edged Sword': aliases.append(name)
    aliases=list(dict.fromkeys(aliases))
    detail=(f'Combat craft: {name}. Style: {style}. Tier: {tier}. Standard variant: yes. '
            f'The FGF Wiki roster lists this as the {style} {tier} standard combat craft. '
            'The archive does not establish current combat statistics, live availability, production cost or unlock prerequisites. '
            'Any separate research-node cost is not the cost of producing one craft. '
            f'Source: {CREDIT}. Snapshot {DATE}.')
    records.append({'id':rid,'kind':'fgf_wiki_reference','name':f'FGF Wiki combat craft — {name}',
        'aliases':aliases,'verification':'community_unverified','server_verified':False,
        'sources':['fgf_wiki','archive'],'detail':detail,
        'provenance':{'source':'FGF Wiki','credit':CREDIT,'generated_at':'2026-12-24T17:58:39.655Z',
          'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/combatShips.json',
          'record_path':f'/ships/{i}','scope':'Public historical game reference; not live-verified on Server #1130.',
          'crosscheck':{'archive_file':'fgf-wiki-data/fr/domains/combatShips.json','record_path':f'/ships/{i}','matched_fields':list(fields)}},
        'source_record':x})
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en',
    'updated_at':DATE,'status':'staging_supplement','scope':'Historical public FGF Wiki roster identities. No live verification or AOTA/SOL governance. Descriptive promotional claims are retained only in original source records.',
    'verification_labels':{'community_unverified':'Community archive evidence; not verified on current Server #1130.'},
    'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},
        'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},
    'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=old+[{'id':DS,'url':RAW+DS+'.json','topic':'FGF Wiki public reference: standard combat craft identities','entities':[],'rules':[]}]
idx['catalog_version']='0.39.0'
idx['updated_at']=DATE
write(idxp,idx)
print('Validated 21 EN/FR identities across three styles and seven tiers. Generated',DS)
