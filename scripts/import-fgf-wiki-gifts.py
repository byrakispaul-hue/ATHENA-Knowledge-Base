#!/usr/bin/env python3
"""Archive gift code lookups; never modify publication/gift-codes.json."""
import collections,hashlib,json,re,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-24'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
ARCH=ROOT/'sources/fgf-wiki'/DATE/'fgf-wiki-data-export.zip'
DS='fgf-wiki-gift-archive'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
PUB_SHA='35202db22e4914aaa69517d9e7f72728d2b934ba'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
def read(p):return json.loads(Path(p).read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
pub_path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'publication/gift-codes.json'
pubbytes=pub_path.read_bytes()
assert hashlib.sha1(b'blob '+str(len(pubbytes)).encode()+b'\0'+pubbytes).hexdigest()==PUB_SHA,'Expected captured publication snapshot only; re-review a changed file.'
pub=json.loads(pubbytes)
pubrows={r['code'].casefold():r for r in pub['items']}
assert len(pubrows)==len(pub['items'])==49
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    en,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/giftCodes.json')) for l in ('en','fr')]
    assert en==fr and len(en)==75
    for l,v in [('en',en),('fr',fr)]:
        assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains']['giftCodes']==v
    assert len({r['code'].casefold() for r in en})==75
    assert all(r['status']=='verified' and re.fullmatch(r'[A-Za-z0-9]{1,32}',r['code']) for r in en)
old_review=read(ROOT/'sources/fgf-wiki'/DATE/'GIFT-CODE-REVIEW.json')
assert {r['code'] for r in old_review['codes']}=={r['code'] for r in en}
counts=collections.Counter();records=[]
for i,r in enumerate(en):
    code=r['code'];p=pubrows.get(code.casefold())
    if p:
        assert p['code']==code and p['status'] in {'candidate','expired','conflicting'}
        counts[p['status']]+=1
        snapshot={k:p.get(k) for k in ('status','verification','expiry_utc','expiry_date','checked_at','source_url')}
        stmt=f'ATHENA publication snapshot {pub["updated_at"]}: {p["status"]}.'
        if p['status']=='candidate':stmt+=' Not confirmed active.'
        elif p['status']=='conflicting':stmt+=' Conflicting reports; not confirmed active.'
        else:stmt+=' Not active in that snapshot.'
        expiry=p.get('expiry_utc') or p.get('expiry_date')
        if expiry:stmt+=' Recorded expiry: '+expiry+'.'
    else:
        counts['not_listed']+=1
        snapshot=None
        stmt=f'ATHENA publication snapshot {pub["updated_at"]}: not listed; not confirmed active.'
    expires=r.get('expiresAt')
    if expires:
        assert expires[:10]<DATE
        stmt+=f' Wiki archived expiry: {expires}; this date had passed by the snapshot review.'
    else:
        stmt+=' Wiki expiry not supplied.'
    detail=f'Historical code lookup only. Wiki label: verified; not present-day proof of validity. {stmt} Archive only: no activation or notification. For current confirmed codes use the Gift Codes service. Source: {CREDIT}. Snapshot {DATE}.'
    records.append({'id':'fgfwiki.gift_archive.'+code.lower(),'kind':'fgf_wiki_reference','name':'FGF Wiki archived gift code — '+code,
        'aliases':['wiki gift code '+code],'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
        'detail':detail,'gift_archive':{'code':code,'wiki_status':r['status'],'wiki_expiry_utc':expires,
            'publication_snapshot':snapshot,'publication_snapshot_date':pub['updated_at'],'publication_blob_sha':PUB_SHA,
            'current_status':'not_verified','archive_only':True,'publish':False,'notify':False,'redemption_recommended':False},
        'provenance':{'source':'FGF Wiki','credit':CREDIT,'archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/giftCodes.json','record_path':f'/{i}'}})
assert counts=={'not_listed':42,'candidate':23,'expired':6,'conflicting':4},counts
assert sum(r['gift_archive']['wiki_expiry_utc'] is not None for r in records)==2
records.insert(0,{'id':'fgfwiki.gift_archive.overview','kind':'fgf_wiki_reference',
    'name':'FGF Wiki archived gift codes — historical overview','aliases':['wiki gift codes archive','wiki gift code archive','wiki historical gift codes'],'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
    'detail':f'Historical gift-code archive contains 75 code records. Compared with the existing ATHENA publication snapshot dated {pub["updated_at"]}: 33 matching codes (23 candidates, 6 expired, 4 conflicting) and 42 not listed. Two Wiki entries have explicit past expiry dates, including one not listed in the publication snapshot. The Wiki marked all 75 verified in its archived data, not evidence they work now. No archived code is activated, published or notified. For current confirmed information use the existing Gift Codes service. For one historical code, use the lookup command below. Source: {CREDIT}. Snapshot {DATE}.',
    'gift_archive':{'total':75,'comparison_counts':dict(counts),'publication_snapshot_date':pub['updated_at'],'publication_blob_sha':PUB_SHA,
        'current_status':'not_verified','archive_only':True,'publish':False,'notify':False,'redemption_recommended':False},
    'provenance':{'source':'FGF Wiki','credit':CREDIT,'archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/giftCodes.json'}})
assert all(len(r['detail'])<1000 for r in records)
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[d for d in idx['datasets'] if d['id']!=DS]
known={r['id'] for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
    'status':'staging_supplement','scope':'Historical lookup only: never use this dataset to populate active gift-code services or notifications. Existing publication statuses preserved separately, with comparison date.',
    'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
    'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
prior.append({'id':DS,'url':'https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'+DS+'.json','topic':'FGF Wiki historical gift code reference, not active code service','entities':[],'rules':[]})
idx['datasets']=prior;idx['catalog_version']='0.48.0';idx['updated_at']=DATE
write(idxp,idx)
print('Gift archive:',len(records),'records',dict(counts))
