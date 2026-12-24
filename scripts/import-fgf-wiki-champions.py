#!/usr/bin/env python3
"""Claim-qualified champion roster supplement. No current availability or numerical skills inferred."""
from pathlib import Path
import json,zipfile,hashlib
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'sources/fgf-wiki/2026-12-24/fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-champions'; DATE='2026-12-24'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
RAW='https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    d=json.loads(z.read('fgf-wiki-data/en/domains/champions.json'))
    fr=json.loads(z.read('fgf-wiki-data/fr/domains/champions.json'))
    for lang in ('en','fr'):
        assert json.loads(z.read(f'fgf-wiki-data/{lang}/all.json'))['domains']['champions']==(d if lang=='en' else fr)
fields=('id','name','code','style','unreleased')
assert len(d['roster'])==len(fr['roster'])==19
assert [{k:r[k] for k in fields} for r in d['roster']]==[{k:r[k] for k in fields} for r in fr['roster']]
assert len({r['id'] for r in d['roster']})==19
assert d['upgradeCosts']==fr['upgradeCosts']
assert {x['id'] for x in d['roster'] if x['unreleased']}=={'steward-aimes','remy-leander','ramos-moai'}
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old={r['id']:r for r in read(ROOT/'extended/champions.json')['records']}
old_skills={r['id']:r for r in read(ROOT/'extended/champion-skills.json')['records']}
old_progress={r['id']:r for r in read(ROOT/'extended/champion-progression.json')['records']}
roster={r['id']:r for r in d['roster']}
assert roster['killer-bee']['tps']==roster['lani-verita']['tps'] and roster['killer-bee']['slg']==roster['lani-verita']['slg']
assert old['champion.ramos_moai']['claims'][0]['value']=='Beam' and roster['ramos-moai']['style']=='ION'
assert 'Corrosive Swarm' in str(old_skills['skill.bee'])
assert 'Hot Pursuit' in str(old_skills['skill.lani'])
records=[]
def add(key,title,aliases,detail,pointer,raw,compare_ids):
    records.append({'id':'fgfwiki.champion.'+key,'kind':'fgf_wiki_reference','name':title,'aliases':aliases,
     'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
     'detail':detail+f' Source: {CREDIT}. Snapshot {DATE}.',
     'provenance':{'source':'FGF Wiki','credit':CREDIT,'generated_at':'2026-12-24T17:58:39.655Z',
      'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/champions.json','record_path':pointer,
      'scope':'Public historical game reference; not live-verified on Server #1130.',
      'compared_existing_records':compare_ids},'source_record':raw})
def norm_style(v):return {'IONIC':'ION'}.get(str(v).upper(),str(v).upper())
skill_keys={'zora-domini':'zora','killer-bee':'bee','eva-von-trier':'eva','cocoon':'cocoon','riian-dessos':'riian','lani-verita':'lani','evan-rogers':'evan','aliya':'aliya','doug-rockwell':'doug','klara':'klara','lucius-pullo':'lucius','ajita':'ajita','lily':'lily','jodie-beart':'jodie','kama-moai':'kama','phade':'phade'}
for i,r in enumerate(d['roster']):
    if r['unreleased']:continue
    key=r['id'].replace('-','_')
    if key=='zora_domini':key='zora_dominii'
    prior='champion.'+key; skill_id='skill.'+skill_keys[r['id']]
    assert prior in old and skill_id in old_skills
    styles={norm_style(c['value']) for c in old[prior]['claims'] if c['field']=='energy_type'}
    assert styles=={r['style']},(r['id'],styles)
    name=r['name']
    detail=f'Champion: {name}. Energy style: {r["style"]} (agrees with existing ATHENA roster). '
    if r['id']=='killer-bee':
        detail+='The Wiki repeats Lani Verita’s entire TPS and SLG list under Killer Bee. Those labels are not reliable for Killer Bee. Existing ATHENA references identify Corrosive Swarm as his space skill; use the existing numerical skill record and current game tooltips rather than the duplicate list.'
    elif r['id']=='lani-verita':
        detail+='The Wiki duplicates this full TPS and SLG list under Killer Bee. Existing ATHENA references independently identify Hot Pursuit as Lani’s active space ability. The remaining duplicate labels are not independently validated; use current tooltips.'
    else:
        tps=r['tps'];slg=r['slg']
        assert set(tps)=={'skill','ultimate','passive','dash'} and all(isinstance(s,str) and s for s in slg+list(tps.values()))
        detail+=f'Wiki ground (TPS) skill labels: skill — {tps["skill"]}; ultimate — {tps["ultimate"]}; passive — {tps["passive"]}; dash — {tps["dash"]}. Wiki space (SLG) labels: '+ '; '.join(slg)+'. These are historical source labels; effects, coefficients, unlock ranks and completeness are not established by this roster.'
    detail+=' The Wiki’s tier rankings and stat recommendations are not verified; consult the existing champion/skill records and current client for effects and availability.'
    add(key,f'FGF Wiki champion — {name}',[f'wiki champion {name}'],detail,f'/roster/{i}',r,[prior,skill_id])
# A comparison only, not a new identity, recruitment route, or active champion assertion.
r=roster['ramos-moai']; i=d['roster'].index(r)
add('ramos_moai_conflict','FGF Wiki champion — Ramos Moai source discrepancy',['wiki champion Ramos Moai'],
    'Ramos Moai: the archived FGF Wiki roster marks him unreleased and labels him ION. Existing ATHENA records instead describe Beam, Legendary and a Season 2 release context with server-dependent availability. The source conflict is unresolved. The Wiki has placeholder skills; do not use them, infer current recruitment availability, or change his existing Beam record on this basis. Verify the current in-game profile.',
    f'/roster/{i}',r,['champion.ramos_moai'])
add('upgrade_cost_review','FGF Wiki champion — Upgrade cost table limitation',['wiki champion upgrade costs'],
    'The archive includes an upgrade-cost table extending to level 200. It does not establish a reliable resource unit or whether rows represent destination-level costs. It must not be used as a Food, fragment or Training Manual calculator. Existing ATHENA records separately document Food costs from level 1 to 150, fragment star promotions and space skill Training Manuals, each with its own scope and caveats. Use those tables for their supported intervals and verify upgrades beyond the documented range in the game client.',
    '/upgradeCosts',d['upgradeCosts'],['progression.food_costs','progression.star_costs','progression.manual_costs','progression.level_cap'])
assert len(records)==18
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[x for x in idx['datasets'] if x['id']!=DS]
known={r['id'] for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
 'status':'staging_supplement','scope':'Historical source-specific roster comparisons; original ordinary champion and calculator routes remain unchanged. No live verification, fixed build rankings or AOTA/SOL governance.',
 'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
 'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},
  'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},
 'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=prior+[{'id':DS,'url':RAW+DS+'.json','topic':'FGF Wiki source-qualified champion roster and skill-label comparisons','entities':[],'rules':[]}]
idx['catalog_version']='0.41.0';idx['updated_at']=DATE
write(idxp,idx)
print('Prepared 16 matching roster entries, one source discrepancy, one cost-table limitation. Excluded two unreleased placeholder champions.')
