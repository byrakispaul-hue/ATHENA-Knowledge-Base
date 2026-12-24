#!/usr/bin/env python3
"""Claim-qualified flagship comparisons from the authorized 2026-12-24 archive.
Existing records remain unchanged and retain their original routes and priority."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'sources/fgf-wiki/2026-12-24/fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-flagships';DATE='2026-12-24'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
RAW='https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    d=json.loads(z.read('fgf-wiki-data/en/domains/flagships.json'))
    fr=json.loads(z.read('fgf-wiki-data/fr/domains/flagships.json'))
    for lang in ('en','fr'):
        assert json.loads(z.read(f'fgf-wiki-data/{lang}/all.json'))['domains']['flagships']==(d if lang=='en' else fr)
assert [r['id'] for r in d['ships']]==[r['id'] for r in fr['ships']]==['gram','opportunity','demerzel','gungnir']
assert d['promotionCosts']==fr['promotionCosts']
assert [r['id'] for r in d['components']]==[r['id'] for r in fr['components']]
assert [r['id'] for r in d['componentQualities']]==[r['id'] for r in fr['componentQualities']]
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old_flag={r['id']:r for r in read(ROOT/'extended/flagships.json')['records']}
old_comp={r['id']:r for r in read(ROOT/'extended/flagship-components.json')['records']}
assert set(old_flag)>={'flagship.'+r['id'] for r in d['ships']}
prom=d['promotionCosts']
assert [r['rank'] for r in prom]==list(range(1,7))
assert all(type(r['blueprintsRequired']) is int and r['blueprintsRequired']>0 for r in prom)
values=[r['blueprintsRequired'] for r in prom]
assert values==[r['blueprints'] for r in old_flag['flagship.promotion_cost_example']['examples']]
assert sum(values)==old_flag['flagship.promotion_cost_example']['total_example_blueprints']==3300
assert all(sum(values[:i+1])==r['cumulative_blueprints'] for i,r in enumerate(old_flag['flagship.promotion_cost_example']['examples']))
assert all(sum(values[r['from_rank']:r['to_rank']])==r['additional_blueprints'] for r in old_flag['flagship.promotion_cost_example']['calculation_examples'])
records=[]
def add(key,title,aliases,detail,pointer,raw,compare_ids):
    records.append({'id':'fgfwiki.flagship.'+key,'kind':'fgf_wiki_reference','name':title,'aliases':aliases,
     'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
     'detail':detail+f' Source: {CREDIT}. Snapshot {DATE}.',
     'provenance':{'source':'FGF Wiki','credit':CREDIT,'generated_at':'2026-12-24T17:58:39.655Z',
      'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/flagships.json','record_path':pointer,
      'scope':'Public historical game reference; not live-verified on Server #1130.',
      'compared_existing_records':compare_ids},'source_record':raw})
# Summaries retain the evidence restrictions in the pre-existing ATHENA records.
# They are deliberately source-qualified lookup routes, not replacements for ordinary ship queries.
summaries={
 'gram':("Gram: Sustained combat and energy-oriented Champion support; the Wiki reports movement-speed and anti-ship passives, Blitz Assault and Ship Killer. "
         "Relentless Strike is described as repeated strikes by the Wiki, but existing community references also describe healing and energy regeneration. Exact current effect, values and unlock rank remain unresolved. No mandatory energy style.",['flagship.gram','flagship.core_styles']),
 'opportunity':("Opportunity: The Wiki describes a trading and attack-oriented flagship; Engine Upgrade and Cargo Expansion are reported trading passives. Tracking Missile scales with ATK in the Wiki. "
         "Existing community information describes Champion-cast follow-up missiles; the exact triggers, base count and current coefficient are unverified. No fixed damage style or guaranteed best build.",['flagship.opportunity','flagship.core_styles']),
 'demerzel':("Demerzel: The Wiki reports attack and INT reduction and an Energy Siphon that reduces the opponent's energy gain. Existing official launch documentation supports enemy ATK and INT reduction at promotion rank 1 and a historical 8-day login reward. "
         "Do not assume the reward remains available or that the debuff's exact coefficient, duration or energy effect is currently verified.",['flagship.demerzel']),
 'gungnir':("Gungnir: The Wiki describes energy-oriented combat pacing and energy suppression at high upgrade levels. It reports around 720 energy per rotation, a 300-energy effect and a scaling bonus up to 25%. "
         "Existing community records characterize the 300 value as reduced enemy energy recovery rather than confirmed immediate drain. The exact trigger, affected attribute and stacking mechanics are unresolved; values are not live verified.",['flagship.gungnir'])}
for i,r in enumerate(d['ships']):
    name=r['title'];detail,ids=summaries[r['id']]
    add(r['id'],f'FGF Wiki flagship — {name}',[f'wiki flagship {name}',f'{name} wiki abilities'],detail,f'/ships/{i}',r,ids)
add('promotion_costs','FGF Wiki flagship — Promotion blueprint cost table',
    ['wiki flagship promotion costs','wiki hull blueprint costs'],
    'Hull blueprint costs by promotion rank, as listed in the Wiki: R1 100; R2 200; R3 400; R4 600; R5 800; R6 1,200. Total from R0 to R6: 3,300. To estimate from an attained rank, sum only subsequent rows to the target. Example R2 to R4: 1,000. These match the existing ATHENA community example, not an independent verification or universal live cost. Hull blueprints differ from component blueprints and Galactic Coin level upgrades.',
    '/promotionCosts',prom,['flagship.promotion_cost_example'])
add('component_labels','FGF Wiki flagship — Component classification comparison',
    ['wiki flagship component types','wiki component classifications'],
    'The Wiki uses five generic component categories: Base, Arsenal, Navigation, Armor and Energy. The existing regional-publisher-based ATHENA record instead identifies five slots as Control Cube (Core), Railgun, Omni Radar, Composite Armor and Thruster. Their exact equivalence to the Wiki labels is not established. Only the installed Core selects damage style. For actual slot attributes and set bonuses, use the existing ATHENA component records and current client, not the generic labels.',
    '/components',d['components'],['component.slot_attributes','component.core','component.set'])
add('component_qualities','FGF Wiki flagship — Component quality comparison',
    ['wiki flagship component qualities','wiki component quality tiers'],
    'The Wiki lists five base qualities: Common, Uncommon, Rare, Epic and Legendary. This is not a complete maximum-quality progression: the existing regional-publisher-based ATHENA record documents a sixth red grade after Legendary component Empowerment +9. The international English name and exact stat increases are not established. Do not equate Empowerment +9 with ordinary level 9 or hull promotion rank. Set bonuses and Energy Resonance must be checked separately.',
    '/componentQualities',d['componentQualities'],['component.quality_progression','component.set','component.resonance'])
idxp=ROOT/'extended/index.json';idx=read(idxp)
old=[x for x in idx['datasets'] if x['id']!=DS]
known={r['id'] for row in old for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert len(records)==7 and not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
 'status':'staging_supplement','scope':'Historical source-specific comparisons; existing ordinary flagship queries remain unchanged. No live verification, fixed build prescription or AOTA/SOL governance.',
 'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
 'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},
  'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},
 'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=old+[{'id':DS,'url':RAW+DS+'.json','topic':'FGF Wiki historical flagship and component comparisons','entities':[],'rules':[]}]
idx['catalog_version']='0.40.0';idx['updated_at']=DATE
write(idxp,idx)
print('Prepared 7 qualified records; cross-checked 4 ship IDs, 6 promotion rows, 5 component IDs and 5 quality IDs in EN/FR.')
