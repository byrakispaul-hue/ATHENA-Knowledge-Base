#!/usr/bin/env python3
"""Import seven source-qualified taxonomy dictionaries, without inferring game mechanics."""
import hashlib, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-24'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
ARCH=ROOT/'sources/fgf-wiki'/DATE/'fgf-wiki-data-export.zip'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
DS='fgf-wiki-taxonomy'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    en,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/taxonomy.json')) for l in ('en','fr')]
    assert en==fr
    for l,v in [('en',en),('fr',fr)]:
        assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains']['taxonomy']==v
    definitions=[
        ('qualityType','quality','Quality categories','Archived quality/color identifiers and integer codes. These are category IDs, not proof of rarity names, upgrade levels, drop rates or strength.'),
        ('flagshipGenres','flagship genres','Flagship genres','Archived flagship genre identifiers. ENERGY is the literal source identifier; the dictionary alone does not establish a mapping to Kinetic or any current fleet matchup rule.'),
        ('starColorType','star colors','Star categories','Archived star category identifiers. These are data labels, not verified system locations, resource bonuses or star map conditions.'),
        ('skillSlotType','skill slots','Skill slots','Archived skill-slot identifiers. The integer codes are internal enum values, not skill damage, cooldowns or slot unlock requirements.'),
        ('skillIndicatorType','skill indicators','Skill indicator shapes','Archived indicator shape categories. The codes do not describe the actual areas, dimensions or behavior of individual skills.'),
        ('weaponDataType','weapon data types','Weapon data types','Archived weapon-data identifiers. The integer codes are not weapon statistics or projectile counts.'),
        ('skillDataType','skill data types','Skill data types','Archived skill-data identifiers. The codes are not numerical cooldowns, charges, durations or skill levels.'),
    ]
    assert [r[0] for r in definitions]==list(en)
    assert sum(map(len,en.values()))==44
    records=[]
    for key,alias,title,meaning in definitions:
        values=en[key]
        entries='; '.join(f'{k} = {v["value"]} ({v["color"]})' if isinstance(v,dict) else f'{k} = {v}' for k,v in values.items())
        detail=f'{meaning} Source dictionary {key}: {entries}. Preserve the original identifiers and numeric codes. Historical reference; current game version may differ. Source: {CREDIT}. Snapshot {DATE}.'
        records.append({'id':'fgfwiki.taxonomy.'+key.lower(),'kind':'fgf_wiki_reference',
            'name':'FGF Wiki taxonomy — '+title,'aliases':['wiki taxonomy '+alias,'wiki taxonomy '+key],
            'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
            'detail':detail,'taxonomy':{'dictionary':key,'entries':values,'meaning':'archived_enum_identifiers_not_game_stats','current_status':'not_verified'},
            'provenance':{'source':'FGF Wiki','credit':CREDIT,'archive_sha256':SHA,'generated_at':'2026-12-24T17:58:39.655Z',
                'language':'en','archive_file':'fgf-wiki-data/en/domains/taxonomy.json','record_path':'/'+key}})
    assert all(len(r['detail'])<1000 for r in records)
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[d for d in idx['datasets'] if d['id']!=DS]
known={r['id'] for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
    'status':'staging_supplement','scope':'Historical source dictionary, not live mechanics or calculation inputs. Do not equate archived codes with in-game numerical values.',
    'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
    'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
prior.append({'id':DS,'url':'https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'+DS+'.json','topic':'FGF Wiki historical taxonomy dictionaries','entities':[],'rules':[]})
idx['datasets']=prior;idx['catalog_version']='0.46.0';idx['updated_at']=DATE
write(idxp,idx)
print('7 dictionaries; 44 exact identifiers')
