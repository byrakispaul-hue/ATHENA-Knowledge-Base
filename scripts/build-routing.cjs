#!/usr/bin/env node
// ATHENA's source of truth is extended/index.json.
// After modifying the manifest or its aliases/rules, run from the repo root:
//   node scripts/build-routing.cjs
// Commit both extended/index.json and extended/routing.json.
// Two shards, same dataset/retrieval caps. Keep champions and flagships in shard 1.
// ATHENA2 uses conservative three-character anchors and exact matching in Kite;
// Anchors only reject impossible matches. Unsupported patterns use fallback rows.
// Share moderately frequent anchors to reduce header size and parsing overhead.
// Exact matcher semantics are preserved; redundant literal OR terms are removed at compile time.
// Kite matchers understand the legacy JSON shards as well as this format.
const fs=require('node:fs');
const path=require('node:path');
function compilePart(ds,v,m,l){
 const rows=[], freq=Object.create(null), anchors=[];
 const grams=s=>{const out=[];for(let i=0;i+3<=s.length;i++){const t=s.slice(i,i+3);if(!out.includes(t))out.push(t);}return out;};
 const literal=t=>{
  if(t.startsWith("@"))return "";
  if(t.startsWith("\\b")&&t.endsWith("\\b"))return t.slice(2,-2);
  if(t.includes(".*")&&!/[\\+?()[\]{}^$]/.test(t))return t.split(".*").sort((a,b)=>b.length-a.length)[0];
  if(!/[\\.*+?()[\]{}^$]/.test(t))return t;
  if(t==="speed.?up")return "speed";
  return "";
 };
 const remember=s=>{const g=grams(s);for(const t of g)freq[t]=(freq[t]||0)+1;return g;};
 for(let i=0;i<ds.length;i++)for(const [id,terms] of ds[i][1]){
  const ts=[...new Set(terms.filter(t=>t.length>=3))];
  if(ts.length){rows.push([i,id,ts]);anchors.push([ts.map(t=>remember(t))]);}
 }
 const a=rows.length;
 for(let i=0;i<ds.length;i++)for(const [id,all] of ds[i][2]){
  const isLiteral=t=>!/[\\.*+?()[\]{}^$]/.test(t)&&!t.startsWith("@");
  const groups=all.map(g=>{const ts=[...new Set(g.split("|").filter(Boolean))];return ts.filter(t=>!isLiteral(t)||!ts.some(u=>u!==t&&isLiteral(u)&&t.includes(u)));});
  rows.push([i,id,groups]);anchors.push(groups.map(g=>g.map(t=>remember(literal(t)))));
 }
 const b=Object.create(null),fallback=[];
 for(let i=0;i<rows.length;i++){
   let best=null,score=Infinity;
   for(const g of anchors[i]){
    if(!g.length||g.some(t=>!t.length))continue;
    const keys=[...new Set(g.map(ts=>ts.reduce((x,y)=>Math.abs(freq[x]-24)<=Math.abs(freq[y]-24)?x:y)))];
    const cost=keys.reduce((s,t)=>s+freq[t],0);
    if(cost<score){best=keys;score=cost;}
   }
   if(!best){fallback.push(i);continue;}
   for(const k of best)(b[k]||(b[k]=[])).push(i);
 }
 const h={v,m,l,n:ds.map(d=>d[0]),a,b,f:fallback};
 return "ATHENA2\n"+JSON.stringify(h)+"\n"+rows.map(r=>JSON.stringify(r)).join("\n");
}
const root=path.resolve(__dirname,'..');
const c=JSON.parse(fs.readFileSync(path.join(root,'extended/index.json'),'utf8'));
const ds=c.datasets.map(d=>[d.id,d.entities.map(e=>[e.id,e.terms]),d.rules.map(r=>[r.id,r.all])]);
const min=Math.max(ds.findIndex(d=>d[0]==='champions'),ds.findIndex(d=>d[0]==='flagships'))+1;
if(min<1||min>=ds.length)throw Error('Required catalog datasets missing or invalid partition');
let best=null;
for(let i=min;i<ds.length;i++){
 const a=compilePart(ds.slice(0,i),c.catalog_version,c.max_datasets,c.max_context_chars);
 const b=compilePart(ds.slice(i),c.catalog_version,c.max_datasets,c.max_context_chars);
 const size=Math.max(a.length,b.length);
 if(!best||size<best.size)best={parts:[a,b],size};
}
const route={schema_version:'2.0.0',catalog_version:c.catalog_version,parts:best.parts};
fs.writeFileSync(path.join(root,'extended/routing.json'),JSON.stringify(route)+'\n');
console.log('Catalog '+c.catalog_version+'; '+ds.length+' datasets; shard sizes '+best.parts.map(p=>p.length).join(', '));
