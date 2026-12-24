#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const records=read(path.join(root,'extended/fgf-wiki-combat-ships.json')).records;
const shards=Array.from({length:128},(_,i)=>read(path.join(root,'extended/smart-index-v3',i+1+'.json')));
const old=process.argv[2] ? Array.from({length:128},(_,i)=>read(path.join(process.argv[2],i+1+'.json'))) : null;
if(old) for(let i=0;i<128;i++)for(const [k,v] of Object.entries(old[i].items))assert.deepStrictEqual(shards[i].items[k],v,'Prior route changed: '+k);
const langs=['en','de','el','it','pt','es','ru'];
const gateSource=process.argv[3] ? read(process.argv[3]) : null;
const routeCheck=async()=>{
 if(!gateSource)return 0;
 const gate=Function('input',gateSource.gate[0]);
 const res=Function('input',gateSource.resolver[0]);
 const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor;
 const remote=AsyncFunction('input','fetch',gateSource.resolver[1]);
 let n=0;
 const resolve=async q=>{
  const candidate=gate({question:q});
  assert(candidate.bucket>=1&&candidate.bucket<=128,q);
  const body=JSON.stringify(shards[candidate.bucket-1]);
  const a=res({candidate,status:200,body});
  const b=await remote({candidate},async url=>({status:200,text:async()=>body}));
  assert.deepStrictEqual(a,b,q);
  n+=2;return a;
 };
 for(const r of records)for(const lang of langs)for(const alias of [r.name,...r.aliases,'record '+r.id]){
  const a=await resolve(alias+' lang:'+lang);
  assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset==='fgf-wiki-combat-ships'&&a.smart.lang===lang&&a.smart.translate===(lang!=='en'),alias+' '+lang);
  assert(a.smart.answer.includes(r.source_record.name)&&a.smart.answer.includes(r.source_record.style)&&a.smart.answer.includes(r.source_record.tier));
  assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('FGF Wiki'));
 }
 for(const name of ['Warframe','Hermit','Justicar'])for(const lang of langs){
  const a=await resolve(name+' research cost lang:'+lang);
  assert(a?.smart_ready&&a.smart.dataset==='fgf-wiki-costs'&&a.smart.answer.includes('43,000,000'),name);
 }
 for(const name of ['Warframe','Fortune','Judgment']){
  const a=await resolve(name);
  assert(!a?.smart_ready||a.smart.dataset!=='fgf-wiki-combat-ships',name);
 }
 return n;
};
routeCheck().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,runtime_checks:n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
