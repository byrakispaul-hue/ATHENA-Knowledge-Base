'use strict';
// Append exact, reviewed-title matches to generated answers. Never change record facts,
// route precedence, private URLs, original evidence, or explicit video directory results.
const fs=require('node:fs'),path=require('node:path');
module.exports=function appendVideoRecommendations(shards,sources){
  const cfg=JSON.parse(fs.readFileSync(path.join(__dirname,'video-recommendations.json'),'utf8'));
  if(cfg.schema!=='athena-video-recommendations-1')throw Error('Invalid recommendations schema');
  const recorded=new Map();
  for(const [dataset,doc] of Object.entries(sources))for(const r of doc.records){
    const list=recorded.get(r.id)||[];list.push(dataset);recorded.set(r.id,list);
  }
  const eligible=new Map();
  for(const r of sources['fgf-wiki-videos'].records)for(const v of r.video_metadata?.public_links||[]){
    if(!/^[A-Za-z0-9_-]{11}$/.test(v.id)||v.url!=='https://www.youtube.com/watch?v='+v.id||
       typeof v.title!=='string'||v.title.length>150||/[<>{}\r\n]|@everyone|@here/.test(v.title))throw Error('Invalid candidate '+v.id);
    eligible.set(v.id,v);
  }
  const selected=new Map(),disabled=new Set(['fgf-wiki-videos','fgf-wiki-gift-archive','fgf-wiki-news','fgf-wiki-taxonomy']);
  for(const g of cfg.groups){
    if(!g.records.length||g.videos.length<1||g.videos.length>2||new Set(g.videos).size!==g.videos.length)throw Error('Invalid group '+g.topic);
    const videos=g.videos.map(id=>{const v=eligible.get(id);if(!v)throw Error('Video not in filtered archive '+id);return v;});
    for(const id of g.records){
      const ds=recorded.get(id);
      if(!ds||ds.length!==1||disabled.has(ds[0])||selected.has(id))throw Error('Invalid or ambiguous mapped record '+id);
      selected.set(id,videos);
    }
  }
  const header={
    en:'🎬 **Related videos — Mirandus Plays** (archived; title match only; content and availability unverified)',
    el:'🎬 **Σχετικά βίντεο — Mirandus Plays** (αρχείο· βάσει τίτλου· περιεχόμενο και διαθεσιμότητα μη επαληθευμένα)',
    de:'🎬 **Passende Videos — Mirandus Plays** (Archiv; Titelbezug; Inhalt und Verfügbarkeit ungeprüft)',
    it:'🎬 **Video correlati — Mirandus Plays** (archivio; corrispondenza del titolo; contenuti e disponibilità non verificati)',
    es:'🎬 **Vídeos relacionados — Mirandus Plays** (archivo; coincidencia de título; contenido y disponibilidad sin verificar)',
    pt:'🎬 **Vídeos relacionados — Mirandus Plays** (arquivo; correspondência de título; conteúdo e disponibilidade não verificados)',
    ru:'🎬 **Связанные видео — Mirandus Plays** (архив; по названию; содержимое и доступность не проверены)'
  };
  const make=(vs,lang)=>'\n\n'+header[lang]+'\n'+vs.map(v=>'- ['+v.title.replace(/([\\\[\]])/g,'\\$1')+']('+v.url+')').join('\n');
  // Choose the same count for every alias of a record. Account for all aliases before
  // changing any shard. If even one link will not fit, omit recommendations for that record instead of shortening facts.
  const entries=new Map();
  for(const s of shards)for(const es of Object.values(s.items))for(const e of es)if(selected.has(e.id)){
    const list=entries.get(e.id)||[];list.push({e,s});entries.set(e.id,list);
  }
  let n=0,links=0,one=0,two=0;const skipped=[];const recommended=new Set();
  for(const [id,vs] of selected){
    const group=entries.get(id);
    if(!group?.length)throw Error('No index entries for '+id);
    let choice=null;
    for(let count=vs.length;count>=1;count--){
      const suffixes=group.map(({e})=>make(vs.slice(0,count),e.kind==='reviewed'?e.lang:'en'));
      // Reviewed records receive their ordinary localized evidence/source footer at runtime.
      if(group.some(({e},i)=>e.answer.length+suffixes[i].length>(e.kind==='reviewed'?1200:1750)))continue;
      const increments=new Map();
      group.forEach(({s},i)=>increments.set(s,(increments.get(s)||0)+JSON.stringify(suffixes[i]).length-2));
      if([...increments].some(([s,extra])=>JSON.stringify(s).length+extra>74000))continue;
      choice={count,suffixes};break;
    }
    if(!choice){skipped.push(id);continue;}
    group.forEach(({e},i)=>{e.answer+=choice.suffixes[i];n++;links+=choice.count});
    if(choice.count===1)one++;else two++;
    for(const v of vs.slice(0,choice.count))recommended.add(v.id);
  }
  return {recommended_records:one+two,skipped,entries:n,link_occurrences:links,one_video_records:one,two_video_records:two,distinct_videos:recommended.size};
};
