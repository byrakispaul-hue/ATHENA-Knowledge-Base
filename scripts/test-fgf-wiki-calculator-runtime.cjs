'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{wikiCost}=require('./fgf-wiki-calculator-runtime.cjs');
const body=fs.readFileSync(path.join(__dirname,'../publication/fgf-wiki-research-costs.json'),'utf8'), db=JSON.parse(body);
const source=JSON.parse(fs.readFileSync(process.argv[2]||path.join(__dirname,'../extended/fgf-wiki-costs.json'),'utf8'));
let checks=0;
for(const r of db.records){const orig=source.records.find(x=>x.id===r.id).calculator;
 for(let a=0;a<r.rows.length;a++)for(let b=a+1;b<=r.rows.length;b++){
 const expected=Object.fromEntries(orig.fields.map(k=>[k,orig.level_rows.slice(a,b).reduce((n,v)=>n+v[k],0)]));
 for(const lang of ['en','de','el','it','pt','es','ru']){const result=wikiCost({record:r.id,from:a,to:b,lang,http_status:200,http_body:body});
 assert.equal(result.status,'ready');assert.deepEqual(result.costs,expected);assert(result.localized&&result.content.includes('HawkEye')&&result.content.includes('2026-12-24')&&result.content.includes('#1130'));checks++;}
 }
}
const q={record:'fgfwiki.cost.combat_craft.warframe',from:0,to:1,lang:'el',http_status:200,http_body:body};
assert.deepEqual(wikiCost(q).costs,{metal:43000000,water:43000000,galacticCoins:34000000,cosmicComponents:10000});
for(const x of [{to:2},{from:-1},{to:0},{from:.5}])assert.equal(wikiCost({...q,...x}).status,'invalid');
for(const x of [{http_status:404},{http_body:'broken'},{record:'x'},{http_body:body.replace('"server_verified":false','"server_verified":true')},{http_body:body.replace('[43000000,43000000,34000000,10000]','[-1,43000000,34000000,10000]')}])assert.equal(wikiCost({...q,...x}).status,'unavailable');
console.log({nodes:db.records.length,intervalLanguageChecks:checks,adversarialChecks:10});
