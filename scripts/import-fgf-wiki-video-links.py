#!/usr/bin/env python3
"""Add bounded direct YouTube pages, preserving the existing GitHub privacy filter."""
import copy,json,re,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DS='fgf-wiki-videos'
path=ROOT/'extended'/(DS+'.json')
data=json.loads(path.read_text())
catalog=json.loads((ROOT/'sources/fgf-wiki/2026-12-24/videos/catalog.json').read_text())
selected={x['id']:x for x in catalog['entries'] if x['scope']=='fgf_title_or_context_candidate'}
assert len(selected)==206
base=[r for r in data['records'] if not r['video_metadata'].get('continuation_page')]
assert len(base)==12
credit='Mirandus Plays (video creator); FGF Wiki (HawkEye and community contributors) for the archived catalog'
def links(ids):
    return [{k:selected[i][k] for k in ('id','title','published','url')} for i in ids]
def suffix(r):
    return next(x.removeprefix('wiki videos ') for x in r['aliases'] if x.startswith('wiki videos '))
def summary(num):
    return f'Historical video metadata only; availability and contents are not verified. Titles and dates are original. Do not treat titles as confirmed game mechanics or current events. Credit: {credit}. Snapshot 2026-12-24.'
page_size=5
directory=copy.deepcopy(base[0])
directory['detail']='Archived catalog: 747 creator video entries, 206 FGF candidates by title and archive context. Other games, ambiguous titles and 38 entries marked deleted are excluded from FGF recommendations. The links below open YouTube directly. Select a topic using its search command to see all candidate videos in pages. '+summary(0)
directory['video_metadata']['public_links']=links(list(selected)[:2])
directory['video_metadata']['public_commands']=['wiki videos '+suffix(r) for r in base[1:]]
out=[directory]
for r in base[1:]:
    topic=suffix(r).replace(' ','-')
    ids=[x['id'] for x in selected.values() if topic in x['topics']]
    assert len(set(ids))==len(ids) and all(i in selected for i in ids)
    total=math.ceil(len(ids)/page_size)
    for page in range(1,total+1):
        a=copy.deepcopy(r)
        chunk=ids[(page-1)*page_size:page*page_size]
        assert chunk
        if page>1:
            a['id']+=f'.page_{page}'
            a['name']+=f' — page {page}'
            a['aliases']=[f'wiki videos {suffix(r)} page {page}']
        elif total>1:
            a['aliases']=list(dict.fromkeys(a['aliases']+[f'wiki videos {suffix(r)} page 1']))
        a['detail']=f'{len(ids)} candidate videos based on titles and archive context. Page {page} of {total}, presenting {len(chunk)} direct YouTube links in date order. '+summary(len(chunk))
        a['video_metadata']={**r['video_metadata'],'ids':chunk,'topic_candidate_count':len(ids),'candidate_count':len(chunk),'page':page,'page_count':total,'continuation_page':page>1,'public_links':links(chunk),'public_commands':([f'wiki videos {suffix(r)} page {page+1}'] if page<total else [])+['wiki videos']}
        out.append(a)
assert {v['id'] for r in out[1:] for v in r['video_metadata']['public_links']}==set(selected)
assert all(len(r['detail'])<1000 for r in out)
data['records']=out
data['dataset_version']='0.2.0'
data['scope']='Historical video metadata directory; source catalog retained and direct YouTube pages provided. No content or link availability validation. No video content used as gameplay evidence.'
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(f'{len(out)} video index records, including {len(out)-12} additional pages')
