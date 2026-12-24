#!/usr/bin/env python3
"""Historical weapon-frame and EXP-module catalogue labels, not current live weapon stats."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'sources/fgf-wiki/2026-12-24/fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-weapons';DATE='2026-12-24'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
RAW='https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    d=json.loads(z.read('fgf-wiki-data/en/domains/weapons.json'))
    fr=json.loads(z.read('fgf-wiki-data/fr/domains/weapons.json'))
    for lang in ('en','fr'):
        assert json.loads(z.read(f'fgf-wiki-data/{lang}/all.json'))['domains']['weapons']==(d if lang=='en' else fr)
assert [r['id'] for r in d['series']]==[r['id'] for r in fr['series']]==['series-1xx','series-2xx','series-3xx']
assert [[(w['id'],w['tier']) for w in r['weapons']] for r in d['series']]==[[(w['id'],w['tier']) for w in r['weapons']] for r in fr['series']]
assert [len(x['weapons']) for x in d['series']]==[5,4,4]
assert len({w['id'] for r in d['series'] for w in r['weapons']})==13
assert [(r['id'],r['name'],r['size']) for r in d['expModules']]==[(r['id'],r['name'],r['size']) for r in fr['expModules']]
assert len(d['expModules'])==3
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old={r['id']:r for r in read(ROOT/'extended/champion-weapons.json')['records']}
assert len(old)==8 and {'weapon.stellar','weapon.glimmer','weapon.particle_storm','weapon.particle_counterflow','weapon.shock_force'}<=old.keys()
records=[]
def add(key,title,aliases,detail,pointer,raw):
    records.append({'id':'fgfwiki.weapon.'+key,'kind':'fgf_wiki_reference','name':title,'aliases':aliases,
     'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
     'detail':detail+f' Source: {CREDIT}. Snapshot {DATE}.',
     'provenance':{'source':'FGF Wiki','credit':CREDIT,'generated_at':'2026-12-24T17:58:39.655Z',
      'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/weapons.json','record_path':pointer,
      'scope':'Public historical game reference; possibly version-specific; not live-verified on Server #1130.',
      'compared_existing_dataset':'champion-weapons'},'source_record':raw})
for i,s in enumerate(d['series']):
    series=s['id'].removeprefix('series-')
    labels='; '.join(f"{w['name']} — {w['tier']}" for w in s['weapons'])
    add('series_'+series,f'FGF Wiki weapon — Series {series}',[f'wiki weapon series {series}',*[f"wiki weapon frame {w['id']}" for w in s['weapons']]],
        f'Historical Wiki catalogue, series {series}: {labels}. The archive lists labels and tier tags only. No verified current weapon identity, compatibility, unlock, effect, drop rate, price or numerical damage value is established. These generic frames have not been mapped to the existing named Champion Weapons (such as Stellar Edict or Particle Storm). They may reflect an older version; check the current client.',
        f'/series/{i}',s)
mods=d['expModules'];labels='; '.join(r['name'] for r in mods)
add('exp_modules','FGF Wiki weapon — Firearm EXP modules',['wiki weapon exp modules','wiki firearm module i','wiki firearm module ii','wiki firearm module iii'],
    f'Historical Wiki labels for weapon experience modules: {labels}. The archive describes these as small, medium and large weapon EXP items; no numeric EXP quantity, conversion rate, required quantity, source or current availability is established. This may reflect an older game version. Do not equate weapon EXP with Champion Food, Training Manuals or component materials.',
    '/expModules',mods)
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[x for x in idx['datasets'] if x['id']!=DS]
known={r['id'] for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert len(records)==4 and not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
 'status':'staging_supplement','scope':'Historical source-specific frame and weapon EXP labels; no current weapon compatibility, stats, costs or availability. Existing Champion Weapons records unchanged.',
 'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
 'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},
  'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},
 'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=prior+[{'id':DS,'url':RAW+DS+'.json','topic':'FGF Wiki historical weapon frame and experience module catalogue','entities':[],'rules':[]}]
idx['catalog_version']='0.42.0';idx['updated_at']=DATE
write(idxp,idx)
print('Prepared 3 series records covering 13 frame IDs and 1 record covering 3 EXP modules.')
