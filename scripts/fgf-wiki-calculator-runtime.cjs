'use strict';
// This function accepts a historical amount table and only computes the stated level interval.
// Nothing is inferred about the current game, cost discounts, prerequisite purchases, or missing fields.
function wikiCost(input) {
 const L={
 en:['Research cost','Metal','Water','Galactic Coins','Cosmic Components','Historical FGF Wiki data; the game version may differ. Not live-verified on Server #1130.','Sum of listed destination-level research costs; excludes prerequisites, bonuses and craft production. Unlisted resources are unknown.','Invalid level range. Choose 0 ≤ current < target ≤','Cost table unavailable or invalid. Check in-game.','Source'],
 de:['Forschungskosten','Metall','Wasser','Galaktische Münzen','Kosmische Komponenten','Historische FGF-Wiki-Daten; die Spielversion kann abweichen. Nicht live auf Server #1130 bestätigt.','Summe der aufgeführten Forschungskosten je Zielstufe; ohne Voraussetzungen, Boni und Schiffsproduktion. Nicht aufgeführte Ressourcen sind unbekannt.','Ungültiger Stufenbereich. Wähle 0 ≤ aktuell < Ziel ≤','Kostentabelle nicht verfügbar oder ungültig. Im Spiel prüfen.','Quelle'],
 el:['Κόστος έρευνας','Μέταλλο','Νερό','Γαλαξιακά νομίσματα','Κοσμικά εξαρτήματα','Ιστορικά δεδομένα του FGF Wiki· η έκδοση παιχνιδιού ενδέχεται να διαφέρει. Δεν έχουν επαληθευτεί ζωντανά στον Server #1130.','Άθροισμα καταγεγραμμένων εξόδων έρευνας ανά επίπεδο-στόχο· χωρίς προαπαιτούμενα, μπόνους ή παραγωγή σκαφών. Οι μη καταγεγραμμένοι πόροι παραμένουν άγνωστοι.','Μη έγκυρο εύρος. Επίλεξε 0 ≤ τρέχον < στόχος ≤','Ο πίνακας κόστους δεν είναι διαθέσιμος ή έγκυρος. Έλεγξε στο παιχνίδι.','Πηγή'],
 it:['Costi di ricerca','Metallo','Acqua','Monete galattiche','Componenti cosmici','Dati storici FGF Wiki; la versione del gioco può differire. Non verificati dal vivo sul Server #1130.','Somma dei costi di ricerca elencati per livello di destinazione; esclusi prerequisiti, bonus e produzione di navi. Le risorse non elencate sono sconosciute.','Intervallo non valido. Scegli 0 ≤ attuale < obiettivo ≤','Tabella dei costi non disponibile o non valida. Verifica nel gioco.','Fonte'],
 pt:['Custos de investigação','Metal','Água','Moedas galácticas','Componentes cósmicos','Dados históricos da FGF Wiki; a versão do jogo pode ser diferente. Não verificados ao vivo no Server #1130.','Soma dos custos de investigação listados por nível alvo; exclui pré-requisitos, bónus e produção de naves. Os recursos não listados são desconhecidos.','Intervalo inválido. Escolhe 0 ≤ atual < alvo ≤','Tabela de custos indisponível ou inválida. Verifica no jogo.','Fonte'],
 es:['Costes de investigación','Metal','Agua','Monedas galácticas','Componentes cósmicos','Datos históricos de FGF Wiki; la versión del juego puede variar. No verificados en directo en el Server #1130.','Suma de costes de investigación por nivel de destino; excluye requisitos, bonificaciones y producción de naves. Los recursos no listados son desconocidos.','Intervalo no válido. Elige 0 ≤ actual < objetivo ≤','Tabla de costes no disponible o no válida. Comprueba en el juego.','Fuente'],
 ru:['Стоимость исследований','Металл','Вода','Галактические монеты','Космические компоненты','Исторические данные FGF Wiki; версия игры может отличаться. Нет проверки на Server #1130 в реальном времени.','Сумма указанных затрат на исследование по целевым уровням; без предварительных условий, бонусов и производства кораблей. Неуказанные ресурсы неизвестны.','Недопустимый диапазон. Выберите 0 ≤ текущий < целевой ≤','Таблица затрат недоступна или недействительна. Проверьте в игре.','Источник']
 };
 const l=Object.hasOwn(L,input.lang)?input.lang:'en',t=L[l],ret=(status,content,costs)=>({status,content,localized:true,...(costs?{costs}:{})});
 try{
  if(+input.http_status!==200||typeof input.http_body!=='string'||input.http_body.length>40000)throw 0;
  const db=JSON.parse(input.http_body);
  if(db.schema!=='athena-fgf-wiki-research-costs-1'||db.verification!=='community_unverified'||db.server_verified!==false||db.snapshot!=='2026-12-24'||!Array.isArray(db.records)||db.records.length!==40||db.url!=='https://fgfwiki.com/en/home')throw 0;
  const id=input.record,group=String(id).match(/^fgfwiki\.cost\.(gvg|combat_craft)\.[a-z0-9_]+$/);
  const hits=db.records.filter(r=>r.id===id);if(!group||hits.length!==1)throw 0;
  const r=hits[0],fields=group[1]==='gvg'?['galacticCoins','cosmicComponents']:['metal','water','galacticCoins','cosmicComponents'];
  if(JSON.stringify(fields)!==JSON.stringify(r.fields)||!Array.isArray(r.rows)||r.rows.length<1||r.rows.length>20||typeof r.name!=='string'||r.name.length>80||/[@*_\x60<>\[\]{}\r\n]/.test(r.name))throw 0;
  const from=input.from,to=input.to;
  if(!Number.isSafeInteger(from)||!Number.isSafeInteger(to)||from<0||to<=from||to>r.rows.length)return ret('invalid',t[7]+' '+r.rows.length+'.');
  const sums=Object.fromEntries(fields.map(k=>[k,0]));
  for(let i=0;i<r.rows.length;i++){
   const row=r.rows[i];if(!Array.isArray(row)||row.length!==fields.length)throw 0;
   for(let j=0;j<fields.length;j++){
    const n=row[j];if(!Number.isSafeInteger(n)||n<0)throw 0;
    if(i>=from&&i<to){sums[fields[j]]+=n;if(!Number.isSafeInteger(sums[fields[j]]))throw 0;}
   }
  }
  const p={metal:1,water:2,galacticCoins:3,cosmicComponents:4},fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,l==='en'?',':l==='ru'?' ':'.');
  const lines=fields.map(k=>'• **'+t[p[k]]+':** '+fmt(sums[k]));
  return ret('ready','🔬 **'+t[0]+' — '+r.name+'**\n**'+from+' → '+to+'**\n\n'+lines.join('\n')+'\n\n'+t[6]+'\n\n⚠️ '+t[5]+'\n📚 **'+t[9]+':** FGF Wiki (HawkEye & community contributors), '+db.snapshot+' — '+db.url,sums);
 }catch(e){return ret('unavailable','⚠️ '+t[8]);}
}
module.exports={wikiCost};
