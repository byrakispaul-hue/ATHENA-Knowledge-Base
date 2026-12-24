#!/usr/bin/env python3
"""Build a historical, metadata-only video directory; no videos fetched or watched."""
import hashlib, json, zipfile, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-24'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
ARCH=ROOT/'sources/fgf-wiki'/DATE/'fgf-wiki-data-export.zip'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
DIRECTORY='sources/fgf-wiki/'+DATE+'/videos'
CREDIT='Mirandus Plays (video creator); FGF Wiki (HawkEye and the original community contributors) for the archived catalog'
DS='fgf-wiki-videos'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def md_escape(v):return v.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('|','\\|').replace('[','\\[').replace(']','\\]').replace('\n',' ')
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    en,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/videos.json')) for l in ('en','fr')]
    assert en==fr and len(en)==747
    for l,v in [('en',en),('fr',fr)]:
        assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains']['videos']==v
    assert len({r['id'] for r in en})==747
    assert all(re.fullmatch(r'[A-Za-z0-9_-]{11}',r['id']) and r['url']=='https://www.youtube.com/watch?v='+r['id'] for r in en)
# Source is a creator-wide catalog. The first 209 entries form a manually inspected
# FGF-era sequence (2025-10-20 to 2026-12-20). Exclude a clearly different game
# and two ambiguous titles; older titles have no explicit FGF title marker.
assert en[119]['title']=="Let's Play WINDROSE!"
assert en[93]['title']=='A Reaction To BETA SURPRISE!'
assert en[152]['title']=='How Am I Doing and Hangout Session!'
assert en[208]['title']=='New Mobile Game! Foundation Galactic Frontier!'
assert en[209]['title']=='Deleted video'
assert not any(re.search(r'foundation galactic frontier|foundation: galactic frontier|\bfgf\b',r['title'],re.I) for r in en[209:])
topics=[
 ('events','Events and challenges',r'trade route|shadowfront|bingo|astral alignment|amusement park|calamity|kaboom|spring wonderland|emerald adventures|rosebud journey|winter olympics|christmas event|arms race|guild mobilization|star of the guild|ruin raiders|anniversary event|immortal ascendancy shrine'),
 ('guild-war','Guild and server-versus-server battles',r'guild v(?:s|rs) guild|guild versus guild|guild duel|\bgvg\b|server (?:versus|vrs|vs) server|\bsvs\b|dominion war(?:fare|zone)|war with server|war with oddy|nova versus oddy|nasa versus|pvp versus server'),
 ('arena','Valor Arena and PvP',r'valor arena|valor season|\bpvp\b|galactic showdown|disciple hunting grounds'),
 ('territory','Territory, planets and exploration',r'planet (?:capture|takeover|war)|star (?:re)?capture|capture two|captures|fight for xarnas|battle for xarnas|map search|star treasure|exploring a level|level \d+ star|level \d+ planet'),
 ('champions','Champions, crew and recruitment',r'\bhero(?:es)?\b|\bchampion\b|\bcrew(?:member| member)?\b|\bevan\b|killer bee|starry recruitment|memory shard|\bpull(?:ing)?\b|stellar fragments|recruitment'),
 ('equipment','Components, weapons and flagships',r'component|empowerment|resonant catalyst|prismatic core|signature weapon|new weapon|weapon system|weapons added|flagship|combat support ships|glimmer oathkeeper'),
 ('development','Building, resources and progression',r'fusion seed|\bcore (?:level )?35\b|new buildings|water and metal|metal and water|\bresources?\b|recycl(?:e|ing)|renewal shop|warp core|cargo container|relentless battle chests|\binventory\b|ship build speed'),
 ('season','Season 2 and migration',r'season (?:2|two)|magnetic resistance|migration|server transfers|change servers'),
 ('gameplay','Gameplay, missions and tips',r'strikeback|combat lab|radiant mode|stand down mechanic|traders? network|trader prince|prince position|port raids|\brall(?:y|ies)\b|fleet swapping|how to play|\bguide\b|\btips?\b|how to|be strong|in a guild|free loot codes'),
 ('updates','Updates, previews and community',r'update|roadmap|developer feedback|new features|anniversary|contest|leak|first look|shutdowns|new mobile game|\bnews\b|next chapter|server #1026 wants you'),
 ('general','Other FGF-era community videos',None),
]
groups={k:[] for k,_,_ in topics}
all_fgf=[];excluded={'deleted_as_archived':0,'other_or_unconfirmed_game':0,'ambiguous_fgf_era_title':0}
catalog=[]
for i,r in enumerate(en):
    title=r['title']
    if title=='Deleted video':status='deleted_as_archived'
    elif i in (93,152):status='ambiguous_fgf_era_title'
    elif i>=209 or i==119:status='other_or_unconfirmed_game'
    else:status='fgf_title_or_context_candidate'
    if status!='fgf_title_or_context_candidate':
        excluded[status]+=1
        catalog.append({**r,'scope':status,'topic':None,'availability':'not_checked'})
        continue
    tags=[k for k,_,pattern in topics if pattern and re.search(pattern,title,re.I)]
    if not tags:tags=['general']
    # Multi-category links are useful; each primary record occurs once in the full catalog.
    item={**r,'scope':status,'topic':tags[0],'topics':tags,'availability':'not_checked',
          'classification':'explicit_title' if re.search(r'foundation:? galactic frontier|\bfgf\b',title,re.I) else 'title_and_archive_context'}
    catalog.append(item);all_fgf.append(item)
    for k in tags:groups[k].append(item)
assert len(all_fgf)==206 and sum(excluded.values())==541 and excluded['deleted_as_archived']==38
assert len(catalog)==747
out=ROOT/DIRECTORY;out.mkdir(parents=True,exist_ok=True)
write(out/'catalog.json',{'schema_version':'1.0.0','source':CREDIT,'snapshot':DATE,'archive_sha256':SHA,
      'source_domain':'fgf-wiki-data/en/domains/videos.json','total_entries':747,'fgf_candidates':206,'excluded':excluded,
      'note':'Titles and publication data only. No video, transcript, audio or availability verification. Categories inferred from title/context, not evidence of video contents. All entries preserved; only FGF candidates are recommended.','entries':catalog})
notes='Historical metadata only. Topics are inferred from titles and archive context, not from viewing the videos. Availability and current game accuracy have not been verified. Videos are community content, not official guidance. A title may appear in several topics. Follow current game and alliance rules.'
index=['# Mirandus Plays — FGF video catalog','',f'Archived on {DATE}. Credit: {CREDIT}.','',notes,'',f'206 candidate FGF videos out of 747 source entries. Excluded from FGF topic recommendations: {excluded["deleted_as_archived"]} marked deleted, {excluded["other_or_unconfirmed_game"]} other/uncertain game, {excluded["ambiguous_fgf_era_title"]} ambiguous titles in the FGF-era range. Full original metadata: [catalog.json](catalog.json).','', '| Topic | Candidate entries |','|---|---:|']
for k,title,_ in topics:
    rows=groups[k]
    if not rows:continue
    index.append(f'| [{title}]({k}.md) | {len(rows)} |')
    lines=['# '+title,'',f'{len(rows)} candidate videos. Credit: {CREDIT}. Snapshot {DATE}.','',notes,'','| Published (UTC date) | Video title |','|---|---|']
    for r in rows:
        lines.append(f'| {r["published"][:10]} | [{md_escape(r["title"])}]({r["url"]}) |')
    (out/(k+'.md')).write_text('\n'.join(lines)+'\n',encoding='utf-8')
(out/'README.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
records=[]
extra_aliases={
 'events':['shadowfront','trade route defense','calamity','kaboom'],
 'guild-war':['gvg','svs','guild duel','dominion warzone'],
 'arena':['valor arena','pvp'],
 'territory':['planet capture','star capture','exploration'],
 'champions':['crew','recruitment','heroes'],
 'equipment':['flagships','weapons','components'],
 'development':['fusion seeds','resources','buildings'],
 'season':['season 2','migration'],
 'gameplay':['tips','strikeback missions','rallies'],
 'updates':['roadmap','patch notes'],
}
sources={'directory':{'title':'Mirandus Plays — archived FGF video directory','url':BASE+'/blob/main/'+DIRECTORY+'/README.md'},
         'fgf_wiki':{'title':'FGF Wiki — HawkEye and community contributors','url':'https://fgfwiki.com/en/home'}}
for k,title,_ in topics:
    rows=groups[k]
    if not rows:continue
    sources[k]={'title':title+' — Mirandus Plays video list','url':BASE+'/blob/main/'+DIRECTORY+'/'+k+'.md'}
    # Only use a small bounded example list; the linked directory has all title/date/url entries.
    sample='; '.join(r['title'].strip()[:105]+' ('+r['published'][:10]+')' for r in rows[:2])
    detail=f'{len(rows)} candidate videos selected by title and archive context. Examples: {sample}. Use Sources to open the full topic list of dated YouTube links. Historical video metadata only; availability and contents are not verified. Do not treat titles as confirmed mechanics, current events or purchase advice. Credit: {CREDIT}. Snapshot {DATE}.'
    records.append({'id':'fgfwiki.videos.'+k.replace('-','_'),'kind':'fgf_wiki_reference',
        'name':'FGF Wiki videos — '+title,'aliases':['wiki videos '+k.replace('-',' '),'wiki video '+k.replace('-',' ')]+['wiki videos '+a for a in extra_aliases.get(k,[])],
        'verification':'community_unverified','server_verified':False,'sources':[k,'fgf_wiki'],'detail':detail,
        'video_metadata':{'candidate_count':len(rows),'ids':[r['id'] for r in rows],'classification':'title_and_archive_context','availability':'not_checked'},
        'provenance':{'source':'FGF Wiki','credit':CREDIT,'archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/videos.json'}})
records.insert(0,{'id':'fgfwiki.videos.directory','kind':'fgf_wiki_reference','name':'FGF Wiki videos — Mirandus Plays directory',
    'aliases':['wiki videos','wiki video directory','wiki videos catalog'],'verification':'community_unverified','server_verified':False,'sources':['directory','fgf_wiki'],
    'detail':f'Archived catalog contains 747 creator video entries, of which 206 are candidate FGF videos by title and archive context. Topics: events, guild/server wars, arena/PvP, territory, champions, equipment, development, season/migration, gameplay, updates and general community videos. Use Sources to open the organized lists with original dates and YouTube links. Other games, ambiguous titles and 38 entries marked deleted are excluded from FGF recommendations. Historical metadata only; availability and contents are not verified. Credit: {CREDIT}. Snapshot {DATE}.',
    'video_metadata':{'total_entries':747,'fgf_candidates':206,'excluded':excluded,'availability':'not_checked'},
    'provenance':{'source':'FGF Wiki','credit':CREDIT,'archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/videos.json'}})
assert all(len(r['detail'])<1000 for r in records)
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[d for d in idx['datasets'] if d['id']!=DS]
known={r['id'] for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
assert not known.intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
    'status':'staging_supplement','scope':'Historical video metadata directory; no content or link availability validation. No video content used as gameplay evidence.',
    'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},'sources':sources,'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
prior.append({'id':DS,'url':'https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'+DS+'.json','topic':'FGF Wiki historical video directory','entities':[],'rules':[]})
idx['datasets']=prior;idx['catalog_version']='0.47.0';idx['updated_at']=DATE
write(idxp,idx)
print('catalog:',len(catalog),'FGF candidates:',len(all_fgf),'excluded:',excluded,'index records:',len(records))
for k,rows in groups.items():print(k,len(rows))
