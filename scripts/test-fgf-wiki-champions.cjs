#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const records=read(path.join(root,'extended/fgf-wiki-champions.json')).records;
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
  assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset==='fgf-wiki-champions'&&a.smart.lang===l&&a.smart.translate===(l!=='en'),q+' '+l);
  assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('FGF Wiki'),q);
 }
 for(const l of langs){
  const bee=await lookup('wiki champion Killer Bee lang:'+l);
  assert(bee.smart.answer.includes('Corrosive Swarm')&&!bee.smart.answer.includes('Hot Pursuit'));
  const ramos=await lookup('wiki champion Ramos Moai lang:'+l);
  assert(ramos.smart.answer.includes('Beam')&&ramos.smart.answer.includes('ION')&&ramos.smart.answer.includes('conflict'));
  const costs=await lookup('wiki champion upgrade costs lang:'+l);
  assert(costs.smart.answer.includes('must not be used')&&costs.smart.answer.includes('150'));
  for(const name of ['Killer Bee','Lani Verita','Ramos Moai','Teresa Lopez']){
   const a=await lookup(name+' lang:'+l);assert(a?.smart_ready&&a.smart.dataset==='champions',name);
  }
  for(const name of ['Steward Aimes','Remy Leander']){
   const a=await lookup('wiki champion '+name+' lang:'+l);
   assert(!a?.smart_ready);
  }
 }
 return checks;
};
run().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,runtime_checks:n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
