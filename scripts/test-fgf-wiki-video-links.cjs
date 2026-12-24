#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const dataset='fgf-wiki-videos',doc=read(path.join(root,'extended',dataset+'.json')),records=doc.records;
const catalog=read(path.join(root,'sources/fgf-wiki/2026-12-24/videos/catalog.json'));
const selected=new Map(catalog.entries.filter(r=>r.scope==='fgf_title_or_context_candidate').map(r=>[r.id,r]));
assert.equal(selected.size,206);
const offered=new Set();
for(const rec of records)for(const v of rec.video_metadata.public_links){
 assert(selected.has(v.id));
 const source=selected.get(v.id);
 for(const key of ['id','title','published','url'])assert.equal(v[key],source[key]);
 offered.add(v.id);
}
assert.equal(offered.size,206);
const shards=Array.from({length:128},(_,i)=>read(path.join(root,'extended/smart-index-v3',i+1+'.json')));
const old=process.argv[2]?Array.from({length:128},(_,i)=>read(path.join(process.argv[2],i+1+'.json'))):null;
let priorOther=0,priorVideo=0;
if(old)for(let i=0;i<128;i++)for(const [k,v] of Object.entries(old[i].items)){
 const curr=shards[i].items[k]||[];
 assert.deepStrictEqual(curr.filter(x=>x.dataset!==dataset),v.filter(x=>x.dataset!==dataset),'Prior nonvideo route changed: '+k);
 for(const e of v.filter(x=>x.dataset===dataset)){assert(curr.some(x=>x.dataset===dataset&&x.id===e.id&&x.canonical===e.canonical),'Prior video route missing: '+k);priorVideo++;}
 priorOther+=v.filter(x=>x.dataset!==dataset).length;
}
const langs=['en','de','el','it','pt','es','ru'];
const run=async()=>{
 if(!process.argv[3])return {};
 const source=read(process.argv[3]),gate=Function('input',source.gate[0]),resolve=Function('input',source.resolver[0]);
 const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor,remote=AsyncFunction('input','fetch',source.resolver[1]);
 const live=process.argv[4]?read(process.argv[4]):null;
 const localize=live?AsyncFunction('input','variables','ai',live.translate):null,format=live?Function('input',live.format):null;
 const cache=new Map(),variables={increment:async()=>{},get:async({scope})=>cache.get(scope),set:async({scope,value})=>cache.set(scope,value)};
 const ai={translate:async({text})=>({text})}; // mock successful translation with exact token preservation
 const badAI={translate:async()=>({text:'invalid 555'})};
 let checks=0,renderChecks=0,maxLength=0;
 const lookup=async q=>{
  const candidate=gate({question:q});assert(candidate.bucket>=1&&candidate.bucket<=128,q);
  const body=JSON.stringify(shards[candidate.bucket-1]),a=resolve({candidate,status:200,body}),b=await remote({candidate},async()=>({status:200,text:async()=>body}));
  assert.deepStrictEqual(a,b,q);checks+=2;return a;
 };
 function checkRendered(text,r){
  assert(!/byrakispaul-hue|github\.com/i.test(text),'Repo identity leaked');
  assert(text.includes('Sources:')&&text.includes('Mirandus Plays'));
  const got=[...text.matchAll(/https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})/g)].map(m=>m[1]);
  assert.deepStrictEqual(got,r.video_metadata.public_links.map(v=>v.id));
  for(const v of r.video_metadata.public_links)assert(text.includes(']('+v.url+')'),v.id);
  for(const q of r.video_metadata.public_commands)assert(text.includes('`'+q+'`'),q);
  assert(text.length<=2600);maxLength=Math.max(maxLength,text.length);renderChecks++;
 }
 for(const r of records)for(const l of langs){
  for(const q of [r.name,...new Set(r.aliases),'record '+r.id]){
   const a=await lookup(q+' lang:'+l);
   assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset===dataset&&a.smart.lang===l&&a.smart.translate===(l!=='en'),q+' '+l);
   assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('Mirandus Plays')&&a.smart.answer.includes('availability and contents are not verified'),q);
   for(const v of r.video_metadata.public_links)assert(a.smart.answer.includes(v.url),v.id);
  }
  if(localize){
   const a=await lookup('record '+r.id+' lang:'+l),input={match:a.smart,service:'video_test'};
   const first=await localize(input,variables,ai);
   checkRendered(format({text:first,match:a.smart,limit:2600}),r);
   // Check both valid cache and unvalidated-translation fallback (URLs stay exact).
   if(l!=='en'){
    const cached=await localize(input,variables,badAI);
    checkRendered(format({text:cached,match:a.smart,limit:2600}),r);
    cache.clear();
    const fallback=await localize(input,variables,badAI);
    checkRendered(format({text:fallback,match:a.smart,limit:2600}),r);
   }
  }
 }
 return {checks,renderChecks,maxLength};
};
run().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,priorOther,priorVideo,...n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
