#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const dataset='fgf-wiki-videos',doc=read(path.join(root,'extended',dataset+'.json')),records=doc.records;
const dir=path.join(root,'sources/fgf-wiki/2026-12-24/videos'),catalog=read(path.join(dir,'catalog.json'));
assert.equal(catalog.entries.length,747);
assert.equal(new Set(catalog.entries.map(r=>r.id)).size,747);
const selected=catalog.entries.filter(r=>r.scope==='fgf_title_or_context_candidate');
assert.equal(selected.length,206);
assert.equal(catalog.entries.filter(r=>r.scope==='deleted_as_archived').length,38);
assert.equal(catalog.entries.filter(r=>r.scope==='other_or_unconfirmed_game').length,501);
assert.equal(catalog.entries.filter(r=>r.scope==='ambiguous_fgf_era_title').length,2);
assert(catalog.entries.every(r=>r.availability==='not_checked'));
const offered=new Set();
for(const rec of records.slice(1)){
 const file=doc.sources[rec.sources[0]].url.split('/').pop();
 const md=fs.readFileSync(path.join(dir,file),'utf8');
 const ids=rec.video_metadata.ids;
 assert.equal(rec.video_metadata.candidate_count,ids.length);
 assert.equal(new Set(ids).size,ids.length);
 const links=[...md.matchAll(/https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})/g)].map(m=>m[1]);
 assert.deepStrictEqual(links,ids);
 for(const id of ids){assert(selected.some(r=>r.id===id));offered.add(id);}
}
assert.equal(offered.size,206);
const shards=Array.from({length:128},(_,i)=>read(path.join(root,'extended/smart-index-v3',i+1+'.json')));
const old=process.argv[2]?Array.from({length:128},(_,i)=>read(path.join(process.argv[2],i+1+'.json'))):null;
if(old)for(let i=0;i<128;i++)for(const [k,v] of Object.entries(old[i].items))assert.deepStrictEqual(shards[i].items[k],v,'Prior route changed: '+k);
const langs=['en','de','el','it','pt','es','ru'];
const run=async()=>{
 if(!process.argv[3])return 0;
 const source=read(process.argv[3]),gate=Function('input',source.gate[0]),resolve=Function('input',source.resolver[0]);
 const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor,remote=AsyncFunction('input','fetch',source.resolver[1]);
 let checks=0;
 const lookup=async q=>{
  const candidate=gate({question:q});assert(candidate.bucket>=1&&candidate.bucket<=128,q);
  const body=JSON.stringify(shards[candidate.bucket-1]),a=resolve({candidate,status:200,body}),b=await remote({candidate},async()=>({status:200,text:async()=>body}));
  assert.deepStrictEqual(a,b,q);checks+=2;return a;
 };
 for(const r of records)for(const l of langs)for(const q of [r.name,...new Set(r.aliases),'record '+r.id]){
  const a=await lookup(q+' lang:'+l);
  assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset===dataset&&a.smart.lang===l&&a.smart.translate===(l!=='en'),q+' '+l);
  assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('Mirandus Plays')&&a.smart.answer.includes('availability and contents are not verified'),q);
  assert(a.smart.answer.includes(doc.sources[r.sources[0]].url),q+' missing topic link');
 }
 for(const l of langs){
  const a=await lookup('wiki videos nonexistent topic lang:'+l);assert(!a?.smart_ready);
  const b=await lookup('wiki videos lang:'+l);assert(b.smart.answer.includes('747')&&b.smart.answer.includes('206')&&b.smart.answer.includes('38 entries marked deleted'));
 }
 return checks;
};
run().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,runtime_checks:n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
