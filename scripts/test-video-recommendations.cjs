'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const cfg=read(path.join(__dirname,'video-recommendations.json')),mapping=new Map(cfg.groups.flatMap(g=>g.records.map(r=>[r,g.videos])));
const catalog=read(path.join(root,'sources/fgf-wiki/2026-12-24/videos/catalog.json'));
const allowed=new Map(catalog.entries.filter(v=>v.scope==='fgf_title_or_context_candidate').map(v=>[v.id,v]));
const old=Array.from({length:128},(_,i)=>read(path.join(process.argv[2],i+1+'.json')));
const next=Array.from({length:128},(_,i)=>read(path.join(root,'extended/smart-index-v3',i+1+'.json')));
const runtime=read(process.argv[3]),render=read(process.argv[4]);
const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
const gate=Function('input',runtime.gate[0]),resolve=AsyncFunction('input','fetch',runtime.resolver[1]);
const localize=AsyncFunction('input','variables','ai',render.translate),format=Function('input',render.format);
const langs=['en','el','de','it','pt','es','ru'];
const cache=new Map(),variables={increment:async()=>{},get:async({scope})=>cache.get(scope),set:async({scope,value})=>cache.set(scope,value)};
const ai={translate:async({text})=>({text})},badAI={translate:async()=>({text:'invalid 555'})};
const extract=t=>[...t.matchAll(/https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})/g)].map(m=>m[1]);
let entries=0,changed=0,resolution=0,renders=0,maxLength=0,shardsChanged=0;
const ids=new Set();
(async()=>{
 for(let i=0;i<128;i++){
  const a=old[i],b=next[i];assert.deepStrictEqual(Object.keys(a.items),Object.keys(b.items));assert.deepStrictEqual(a.labels,b.labels);
  if(JSON.stringify(a)!==JSON.stringify(b))shardsChanged++;
  for(const [k,oldEntries] of Object.entries(a.items)){
   const nn=b.items[k];assert.equal(nn.length,oldEntries.length);
   for(let j=0;j<nn.length;j++){
    const x=oldEntries[j],y=nn[j];entries++;assert.deepStrictEqual({...y,answer:x.answer},x);
    if(y.answer===x.answer)continue;
    changed++;ids.add(x.id);assert(mapping.has(x.id));assert(y.answer.startsWith(x.answer+'\n\n'));
    const suffix=y.answer.slice(x.answer.length),vids=extract(suffix);assert(vids.length>=1&&vids.length<=2);assert.deepStrictEqual(vids,mapping.get(x.id).slice(0,vids.length));
    for(const id of vids){assert(allowed.has(id));assert(suffix.includes(allowed.get(id).url));}
    assert(!/fgf-wiki-(gift-archive|videos|news|taxonomy)/.test(y.dataset));
    let q=y.canonical;
    if(y.calc)q=q.replace('{a}',y.calc.first).replace('{b}',y.calc.first+1);
    // Each original alias must still resolve to the original result, with only the appendix added.
    const lang=y.kind==='reviewed'?y.lang:'en',candidate=gate({question:q+' lang:'+lang});
    const lookup=async ss=>resolve({candidate},async()=>({status:200,text:async()=>JSON.stringify(ss[candidate.bucket-1])}));
    const prev=await lookup(old),curr=await lookup(next);assert.equal(curr.smart_ready,prev.smart_ready);
    if(curr.smart_ready){assert.equal(curr.smart.id,prev.smart.id);assert.equal(curr.smart.dataset,prev.smart.dataset);}
    resolution+=2;
   }
  }
 }
 for(const id of ids)for(const lang of langs){
  const q='record '+id+' lang:'+lang,candidate=gate({question:q});
  const a=await resolve({candidate},async()=>({status:200,text:async()=>JSON.stringify(next[candidate.bucket-1])}));assert(a.smart_ready,q);assert.equal(a.smart.id,id);
  const v=extract(a.smart.answer),extra=extract(a.smart.answer.slice(a.smart.answer.lastIndexOf('🎬')));assert(extra.length>=1&&extra.length<=2,q);assert.deepStrictEqual(extra,mapping.get(id).slice(0,extra.length),q);
  for(const mode of [ai,badAI]){
   if(mode===badAI)cache.clear();
   const s=await localize({match:a.smart,service:'video_recommendation_test'},variables,mode);
   const out=format({text:s,match:a.smart,limit:2600});
   assert.deepStrictEqual(extract(out),v,q);assert(out.includes('Mirandus Plays'),q);assert(!/byrakispaul-hue|github\.com/i.test(out),q);
   assert(out.length<=2600);maxLength=Math.max(maxLength,out.length);renders++;
  }
 }
 const q=gate({question:'what is fusion seed refinery lang:el'});
 const a=await resolve({candidate:q},async()=>({status:200,text:async()=>JSON.stringify(next[q.bucket-1])}));
 assert(a.smart_ready&&a.smart.id==='building.fusion_refinery'&&extract(a.smart.answer).includes('Sbi5GUrOmpE'));
 console.log(JSON.stringify({entries,changed,records:ids.size,resolution,renders,maxLength,shardsChanged,maxShard:Math.max(...next.map(s=>JSON.stringify(s).length))}));
})().catch(e=>{console.error(e);process.exit(1)});
