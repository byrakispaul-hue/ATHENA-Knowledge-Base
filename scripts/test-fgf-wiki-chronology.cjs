#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const records=['fgf-wiki-events','fgf-wiki-news'].flatMap(dataset=>read(path.join(root,'extended',dataset+'.json')).records.map(r=>({...r,dataset})));
for(const r of records){assert.equal(r.archive_metadata.calendar_publish,false);assert.equal(r.archive_metadata.feed_publish,false);assert.equal(r.archive_metadata.current_status,'not_verified');}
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
 for(const r of records)for(const l of langs)for(const q of [r.name,...r.aliases,'record '+r.id]){
  const a=await lookup(q+' lang:'+l);
  assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset===r.dataset&&a.smart.lang===l&&a.smart.translate===(l!=='en'),q+' '+l);
  assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('FGF Wiki'),q);
  assert(a.smart.answer.includes('Historical reference only; not a current event or announcement'),q);
 }
 for(const l of langs){
  const a=await lookup('wiki event nonexistent topic lang:'+l);assert(!a?.smart_ready);
  const b=await lookup('wiki event united frontline lang:'+l);assert(b.smart.answer.includes('suspended')&&b.smart.answer.includes('not proof'));
  const c=await lookup('wiki news great recycling editorial lang:'+l);assert(c.smart.answer.includes('opinion article')&&c.smart.answer.includes('not independently established'));
  const d=await lookup('wiki event guild versus guild lang:'+l);assert(d.smart.answer.includes('prohibit attacks on player trade deliveries'));
  const e=await lookup('wiki news migration wave 3 lang:'+l);assert(e.smart.answer.includes('does not include #1130'));
 }
 return checks;
};
run().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,runtime_checks:n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
