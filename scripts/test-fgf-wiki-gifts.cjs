#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),read=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const dataset='fgf-wiki-gift-archive',doc=read(path.join(root,'extended',dataset+'.json')),records=doc.records;
assert.equal(records.length,76);
const codes=records.filter(r=>r.gift_archive.code);
assert.equal(new Set(codes.map(r=>r.gift_archive.code.toLowerCase())).size,75);
const counts={};
for(const r of records){
 const g=r.gift_archive;
 assert.equal(r.server_verified,false);assert.equal(g.current_status,'not_verified');
 assert.equal(g.archive_only,true);assert.equal(g.publish,false);assert.equal(g.notify,false);assert.equal(g.redemption_recommended,false);
 assert(r.aliases.every(a=>a.startsWith('wiki ')));
 if(g.code){const s=g.publication_snapshot?.status||'not_listed';counts[s]=(counts[s]||0)+1;}
}
assert.deepStrictEqual(counts,{expired:6,not_listed:42,conflicting:4,candidate:23});
assert.equal(codes.filter(r=>r.gift_archive.wiki_expiry_utc).length,2);
assert(codes.find(r=>r.gift_archive.code==='NEWFRONTIER').detail.includes('2026-06-26T23:59:00Z'));
assert(codes.find(r=>r.gift_archive.code==='HERPOWER').detail.includes('2026-04-08T11:59:00Z'));
const shards=Array.from({length:128},(_,i)=>read(path.join(root,'extended/smart-index-v3',i+1+'.json')));
const old=process.argv[2]?Array.from({length:128},(_,i)=>read(path.join(process.argv[2],i+1+'.json'))):null;
if(old)for(let i=0;i<128;i++)for(const [k,v] of Object.entries(old[i].items))assert.deepStrictEqual(shards[i].items[k],v,'Prior route changed: '+k);
const langs=['en','de','el','it','pt','es','ru'];
const run=async()=>{
 if(!process.argv[3])return {};
 const source=read(process.argv[3]),gate=Function('input',source.gate[0]),resolve=Function('input',source.resolver[0]);
 const AsyncFunction=Object.getPrototypeOf(async function(){}).constructor,remote=AsyncFunction('input','fetch',source.resolver[1]);
 const live=process.argv[4]?read(process.argv[4]):null;
 const localize=live?AsyncFunction('input','variables','ai',live.translate):null,format=live?Function('input',live.format):null;
 const cache=new Map(),variables={increment:async()=>{},get:async({scope})=>cache.get(scope),set:async({scope,value})=>cache.set(scope,value)};
 const ai={translate:async({text})=>({text})};
 const badAI={translate:async()=>({text:'invalid 555'})};
 let checks=0,renderChecks=0,maxLength=0;
 const lookup=async q=>{
  const candidate=gate({question:q});assert(candidate.bucket>=1&&candidate.bucket<=128,q);
  const body=JSON.stringify(shards[candidate.bucket-1]),a=resolve({candidate,status:200,body}),b=await remote({candidate},async()=>({status:200,text:async()=>body}));
  assert.deepStrictEqual(a,b,q);checks+=2;return a;
 };
 function checkRendered(text,r){
  assert(!/byrakispaul-hue|github\.com/i.test(text),'Repo identity leaked');
  assert(text.includes('FGF Wiki'));
  if(r.gift_archive.code)assert(text.includes('Archived code (not a redemption recommendation): `'+r.gift_archive.code+'`'));
  else assert(text.includes('`wiki gift code CODE`'));
  assert(text.length<=2600);maxLength=Math.max(maxLength,text.length);renderChecks++;
 }
 for(const r of records)for(const l of langs){
  for(const q of [r.name,...new Set(r.aliases),'record '+r.id]){
   const a=await lookup(q+' lang:'+l);
   assert(a?.smart_ready&&a.smart.id===r.id&&a.smart.dataset===dataset&&a.smart.lang===l&&a.smart.translate===(l!=='en'),q+' '+l);
   assert(a.smart.answer.includes('Not live-verified')&&a.smart.answer.includes('FGF Wiki')&&a.smart.answer.includes('Gift Codes service'),q);
   if(r.gift_archive.code)assert(a.smart.answer.includes('Historical code lookup only')&&a.smart.answer.includes('not present-day proof'));
  }
  if(localize){
   const a=await lookup('record '+r.id+' lang:'+l),input={match:a.smart,service:'gift_test'};
   const first=await localize(input,variables,ai);
   checkRendered(format({text:first,match:a.smart,limit:2600}),r);
   if(l!=='en'){
    const cached=await localize(input,variables,badAI);
    checkRendered(format({text:cached,match:a.smart,limit:2600}),r);
    cache.clear();
    const fallback=await localize(input,variables,badAI);
    checkRendered(format({text:fallback,match:a.smart,limit:2600}),r);
   }
  }
 }
 for(const l of langs){
  const a=await lookup('wiki gift code nonexistentcode lang:'+l);assert(!a?.smart_ready);
  const b=await lookup('gift codes lang:'+l);assert(b?.smart?.dataset!==dataset);
  const c=await lookup('NEWFRONTIER lang:'+l);assert(c?.smart?.dataset!==dataset);
 }
 return {checks,renderChecks,maxLength};
};
run().then(n=>console.log(JSON.stringify({prior_keys:old?old.reduce((x,s)=>x+Object.keys(s.items).length,0):null,...n,max_shard_chars:Math.max(...shards.map(s=>JSON.stringify(s).length))}))).catch(e=>{console.error(e);process.exit(1)});
