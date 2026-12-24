#!/usr/bin/env node
'use strict';
// Offline/staging arithmetic only: source table rows assumed destination-level costs.
// No prerequisites, account discounts, live status, or bonus stacking are inferred.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const db=JSON.parse(fs.readFileSync(path.join(__dirname,'../extended/fgf-wiki-costs.json'),'utf8'));
const records=new Map(db.records.map(r=>[r.id,r]));
function calculate(id,from,to){
 const rec=records.get(id);if(!rec)throw new Error('Unknown research record: use an exact FGF Wiki record ID.');
 const t=rec.calculator,{fields,level_rows:rows}=t;
 if(!Number.isSafeInteger(from)||!Number.isSafeInteger(to)||from<0||to<=from||to>rows.length)throw new Error('Invalid level range: require 0 <= current < target <= '+rows.length);
 const allowed=new Set(['metal','water','galacticCoins','cosmicComponents']);
 assert(fields.length>0&&new Set(fields).size===fields.length&&fields.every(k=>allowed.has(k)),'Unexpected resource fields');
 const totals=Object.fromEntries(fields.map(k=>[k,0]));
 rows.forEach((row,i)=>{
  assert.equal(row.level,i+1,'Non-contiguous source level table');
  for(const k of fields){
   assert(Number.isSafeInteger(row[k])&&row[k]>=0,'Invalid source amount');
   if(row.level>from&&row.level<=to){totals[k]+=row[k];assert(Number.isSafeInteger(totals[k]),'Unsafe integer total');}
  }
 });
 return {id,name:rec.source_record.name,current_level:from,target_level:to,costs:totals,source:'FGF Wiki (2026-12-24 snapshot)',
  status:'community_unverified',server_verified:false,
  qualification:'Sum of listed rows current+1 through target. Assumes rows are destination-level research costs. Excludes prerequisites, discounts, production prices and live verification.'};
}
function selfTest(){
 let checks=0;
 for(const r of records.values()){
  const t=r.calculator,rows=t.level_rows,n=rows.length;
  assert.deepEqual(calculate(r.id,0,n).costs,t.sum_all_listed_rows);checks++;
  // Verify every possible interval against independent row summation.
  for(let a=0;a<n;a++)for(let b=a+1;b<=n;b++){
   const expected=Object.fromEntries(t.fields.map(k=>[k,rows.slice(a,b).reduce((s,x)=>s+x[k],0)]));
   assert.deepEqual(calculate(r.id,a,b).costs,expected);checks++;
  }
 }
 assert.deepEqual(calculate('fgfwiki.cost.gvg.speedup',0,10).costs,{galacticCoins:3330000,cosmicComponents:2250});checks++;
 assert.deepEqual(calculate('fgfwiki.cost.combat_craft.warframe',0,1).costs,{metal:43000000,water:43000000,galacticCoins:34000000,cosmicComponents:10000});checks++;
 assert.deepEqual(calculate('fgfwiki.cost.combat_craft.kw',1,2).costs,{metal:400000,water:400000,galacticCoins:320000,cosmicComponents:190});checks++;
 for(const args of [['missing',0,1],['fgfwiki.cost.gvg.speedup',-1,2],['fgfwiki.cost.gvg.speedup',2,2],['fgfwiki.cost.gvg.speedup',0,11],['fgfwiki.cost.gvg.speedup',0.5,2]]){assert.throws(()=>calculate(...args));checks++;}
 return {research_nodes:records.size,checks,scope:'Offline arithmetic only; not live gameplay validation.'};
}
if(require.main===module){
 try{
  if(process.argv[2]==='--test')console.log(JSON.stringify(selfTest(),null,2));
  else if(process.argv[2]==='--list')console.log(JSON.stringify([...records.keys()],null,2));
  else {
   const [id,a,b]=process.argv.slice(2);
   if(process.argv.length!==5||!/^\d+$/.test(a||'')||!/^\d+$/.test(b||''))throw new Error('Usage: node scripts/fgf-wiki-research-cost.cjs <record-id> <current-level> <target-level> (or --test / --list)');
   console.log(JSON.stringify(calculate(id,Number(a),Number(b)),null,2));
  }
 }catch(e){console.error(e.message);process.exitCode=1;}
}
module.exports={calculate,selfTest};
