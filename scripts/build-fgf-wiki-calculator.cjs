'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const source=process.argv[2]||path.join(root,'extended/fgf-wiki-costs.json');
const d=JSON.parse(fs.readFileSync(source,'utf8'));
const records=d.records.map(r=>{
 const c=r.calculator, fields=c.fields, rows=c.level_rows;
 assert(r.verification==='community_unverified'&&r.server_verified===false);
 assert.deepEqual(fields,r.id.includes('.gvg.')?['galacticCoins','cosmicComponents']:['metal','water','galacticCoins','cosmicComponents']);
 assert(/^[a-z0-9._]+$/.test(r.id)&&rows.length>0&&rows.length<=20);
 return {id:r.id,name:r.source_record.name,fields,rows:rows.map((v,i)=>{
  assert.equal(v.level,i+1);
  return fields.map(k=>{assert(Number.isSafeInteger(v[k])&&v[k]>=0);return v[k]})
 })};
});
assert.equal(records.length,40);
assert.equal(new Set(records.map(r=>r.id)).size,40);
let b={schema:'athena-fgf-wiki-research-costs-1',snapshot:'2026-12-24',source:'FGF Wiki (HawkEye and the original community contributors)',url:'https://fgfwiki.com/en/home',verification:'community_unverified',server_verified:false,records};
let body=JSON.stringify(b);assert(body.length<40000);
fs.mkdirSync(path.join(root,'publication'),{recursive:true});
fs.writeFileSync(path.join(root,'publication/fgf-wiki-research-costs.json'),body+'\n');
console.log({records:records.length,chars:body.length});
