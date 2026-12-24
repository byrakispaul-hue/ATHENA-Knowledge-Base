#!/usr/bin/env python3
"""Index source-qualified historical FGF Wiki strategy guides; leave existing evidence intact."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-24'
ARCH=ROOT/'sources/fgf-wiki'/DATE/'fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-guides'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    d,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/guides.json')) for l in ('en','fr')]
    for l,v in [('en',d),('fr',fr)]:
        assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains']['guides']==v
assert [(r['id'],r['category']) for r in d]==[(r['id'],r['category']) for r in fr]
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[x for x in idx['datasets'] if x['id']!=DS]
known={r['id']:r for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
# Concise independently curated summaries. Source dates do not prove current validity.
rows=[
('beacon-fest-guide','beacon fest','Historical August event guide: Navigation Plan, commission and calibration tasks feed event currencies into the Navigation Dock and market. The quoted 0.01% draw probability, shop threshold, price estimates and end-of-event conversions are not verified for current or future events. An expected number of draws is not a guaranteed acquisition cost. Check current event odds, caps and expiry; do not treat the archived event as active.','limited.navigation_day limited.navigation_quests limited.navigation_calibration limited.navigation_currency'),
('economy-recycling-guide','economy recycling','The historical guide describes Renewal Shop conversion of eligible surplus blueprints, components and oath crystals into Loopback Tokens, plus Appearance Shop cosmetic rotations. Check current eligibility, redemption quotas, expiry and passive bonus details; do not assume the archived five-week gate, monthly refresh or cosmetic bonuses apply to every server or item.','economy.renewal economy.appearance'),
('aromabloom-trade-war','aromabloom trade war','Guild defense activity: commissions contribute to Chest Analysis; members coordinate against event NPC enemies and help disrupted allies. The archive reports 20 guild members, at least one non-neutral Planet Hub and full analysis, but actual eligibility, timing, rating and rewards require current event confirmation. AOTA and Server #1130 rules prohibit attacks on player trade deliveries and protected hubs; NPC event defense does not override them.','event.trade_route event.trade_chests season.aromabloom'),
('season2-siwenna-guide','siwenna season 2','Historical Siwenna overview: magnetic storms, Resistance, Shield Tower, Ore Refinery, Home Ports and seasonal occupation. The current published season records distinguish solo and rally resistance and later settlement changes. Check the actual server phase: the announced #1130 launch was 2026-11-23 UTC, not an end date. Do not infer permanent bonuses, current map unlocks or a universal end date from the guide.','season.overview season.storm season.rally season.buildings season.rollout season.settlement_map'),
('fusion-seed-guide','fusion seed level 35','The archive covers Fusion Seed production, Epoch research and the level-35 expansion. Existing developer documentation identifies Energy Core level 33 as the fourth Battle Queue milestone. Read current Epoch and refinery prerequisites; do not infer missing cost rows, exact upgrade timers or that all advanced facilities share identical unlocks.','building.energy_core building.fourth_queue building.fusion_refinery research.fusion_power building.epoch_unlock' ),
('fleet-power','mastering fleet power','Compare Craft Energy Type, Champion matching, Flagship Core Style, and formation order separately. Documented favorable energy matchup is 5% damage, and two or three matching Champions grant 10% or 20% ATK, DEF and INT. These are not a combined damage formula. Displayed fleet power, stats, skills and current formation determine different parts of combat; no guaranteed win.','combat.counter combat.synergy combat.core combat.order combat.stats'),
('t7-economy','resource management','Short historical beginner guide on gathering resources and developing Energy Core. The Core supplies operational Power; it is not itself a universal resource-generation formula. Check actual production rooms, water consumption, storage and inventory before upgrading.','economy.basics economy.farming building.energy_core'),
('t8-economy','trade routes','Historical guide suggests using unlocked trade routes for income. Actual yield, travel time, cargo, attempts and protection depend on route and current rules. Compare current commissions and cargo upgrades, not an assumed passive fixed income.','trading.shipping trading.route_plan trading.cargo'),
('port-occupation','port occupation','Historical port guide: in-game Chairman and Executive Manager declare; normal Planet Port eligibility requires nearby guild Star Port territory, with first L1 Planet Port exception; Star Port requires a Planet Port in that system. Existing documented cap is 24 total after research (16 Planet and 8 Star), not initial capacity. Check protection, Trade Era, current limits and local diplomacy.','territory.declaration territory.capacity territory.battle territory.protection'),
('home-port','home port','Home Port settlement provides location-specific trade and progression benefits. The archived original guide describes recall charges recovering every 15 minutes, not a universal repair timer. War Frenzy can block recall and repairs. Check current settlement eligibility, actual rewards and the distinction between Planet Port settlement and Star Port garrison.','territory.home_settlement territory.home_recall territory.home_buffs territory.garrison combat.frenzy'),
('vip-program','gtc vip program','Historical community interview describes an invitation-only GTC service and possible benefits; current eligibility, selection weighting, availability, contact instructions and rewards are not guaranteed. Verify any invitation via official support; do not spend money or share account credentials to obtain status.','account.gtc_vip account.support'),
('combat-math','combat math','Snakebite (#1003) reported normal attacks at one-second intervals, first Champion skills at second four and a nine-second cycle in a historical setup, plus approximate 20-CP lead effect. These observations are not a universal timing or damage formula. Exact shield scaling and CP effect require current controlled evidence; avoid extrapolating damage or win probability.','combat.timeline combat.cp combat.stats combat.counter'),
('gungnir-guide','gungnir flagship','Snakebite (#1003) describes max-upgrade Gungnir as an energy-control Flagship, with effects on own and enemy energy and extended combat. The archived 720/300 values, 25% scaling and recommended lineups are setup-specific, not guaranteed current. Compare actual skill, energy, component and promotion details; no universal purchase or lineup recommendation.','flagship.gungnir flagship.core_styles combat.core'),
('prismatic-cores','prismatic core breakthroughs','Snakebite (#1003) discusses historical chance-based Prismatic Core progression and balancing levels across flagships. The quoted 4% probability and 40th-attempt guarantee are not established for all current upgrade levels. Distinguish normal component Breakthrough, Empowerment and chance-based stages; inspect the actual upgrade screen before using rare materials.','component.breakthrough component.empower_cost flagship.breakthrough'),
('guild-vouchers','guild vouchers optimization','Snakebite (#1003) describes vouchers from guild activities and historical extra Shrine/Tribute runs. Existing records distinguish guild rewards, store offers and activity caps. Do not assume the archived 2,500/3,000 vouchers per run or ten extra runs are current universal allowances. Check actual limits and stock.','guild.vouchers economy.guild_earn economy.guild_speed explore.shrine_assist daily.tribute'),
('resource-priority','advanced resource management','Snakebite (#1003) describes historical scarcity and value of resources, premium materials and speedups. Resource needs change with progression. Compare actual inventory, requirements and shop prices; the archived discount, paid package value and universal resource priority are not guaranteed. No purchase recommendation.','economy.materials economy.speedups economy.inventory'),
('building-priority','building upgrade priorities','Snakebite (#1003) suggests prioritizing Crew Cabins and Cargo Holds, then Repair Cabins and Research Office. Prerequisites and server progression take precedence; after establishing Fusion production, the documented level-33 fourth fleet milestone may be more relevant. Crew Cabin time reduction and trade cargo are separate effects; check actual upgrades.','building.priority building.crew_cabins building.cargo_holds building.fourth_queue'),
('home-port-repair','home port self repair','Snakebite (#1003) reports passive durability recovery for eligible active fleets docked at Home Port, excluding trade-route and hangar craft. Existing documentation requires being out of combat for Home Port Logistics; War Frenzy may block recovery. Destroyed craft replacement, HP healing and repair modules are distinct. No guaranteed free repair of destroyed ships.','combat.repair combat.home_logistics combat.frenzy'),
('build-queue-trick','second construction queue','Snakebite (#1003) describes a historical 24-hour temporary second construction queue and reports projects continuing after the queue window closes. The quoted 500 Credits price and continuation behavior are not independently confirmed for current accounts. Check the current client, queue timer and upgrade eligibility before activating it. This is separate from the fourth Battle Queue.','building.priority building.fourth_queue economy.speedups'),
]
assert [r[0] for r in rows]==[x['id'] for x in d]
records=[]
for i,(key,alias,detail,refs) in enumerate(rows):
    r=d[i]
    compared=refs.split()
    # Existing evidence IDs must be real. Correct references are explicit pointers, not new verification.
    assert not set(compared)-known.keys(),(key,set(compared)-known.keys())
    contributors=[r['credit']] if r.get('credit') else []
    if key in ['port-occupation','home-port']:contributors.append('Mod Liannin (acknowledged in guide)')
    if key=='season2-siwenna-guide':contributors.append('murpo (map credit in guide)')
    credit=CREDIT+('; '+'; '.join(contributors) if contributors else '')
    records.append({'id':'fgfwiki.guide.'+key.replace('-','_'),'kind':'fgf_wiki_reference','name':'FGF Wiki guide — '+('Beacon Fest' if key=='beacon-fest-guide' else r['title']),
    'aliases':['wiki guide '+alias],'verification':'community_unverified','server_verified':False,
    'sources':['fgf_wiki','archive'],
    'detail':detail+' Historical reference, possibly from an earlier game version. Source: '+credit+'. Guide published '+r['publishDate'][:10]+'; snapshot '+DATE+'.',
    'provenance':{'source':'FGF Wiki','credit':credit,'generated_at':'2026-12-24T17:58:39.655Z',
    'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/guides.json','record_path':f'/{i}',
    'published_at':r['publishDate'],'scope':'Historical source; not live-verified on Server #1130; does not supersede existing verified records or local rules.',
    'compared_existing_records':compared},'source_record':r})
assert len(records)==19 and not set(known).intersection(r['id'] for r in records)
assert all(len(r['detail'])<1000 for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
'status':'staging_supplement','scope':'19 historical strategy guides; possible version differences. No live event, spending or access claims. Existing evidence and local rules preserved.',
'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=prior+[{'id':DS,'url':'https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'+DS+'.json','topic':'FGF Wiki historical strategy guides','entities':[],'rules':[]}]
idx['catalog_version']='0.44.0';idx['updated_at']=DATE
write(idxp,idx)
print('Prepared',len(records),'historical guides.')
