#!/usr/bin/env python3
"""Source-qualified Galactic Codex summaries, not live facts or replacements."""
from pathlib import Path
from collections import Counter
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/'sources/fgf-wiki/2026-12-24/fgf-wiki-data-export.zip'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
DS='fgf-wiki-codex';DATE='2026-12-24'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
RAW='https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    d,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/codex.json')) for l in ('en','fr')]
    for l,v in [('en',d),('fr',fr)]:
        assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains']['codex']==v
assert [(r['id'],r['category']) for r in d['topics']]==[(r['id'],r['category']) for r in fr['topics']]
assert Counter(r['category'] for r in d['topics'])=={'COMBAT':10,'ALLIANCE':10,'COMMERCE':8,'CREW_NEXUS':7,'BASE_DEVELOPMENT':5,'PROGRESSION':5}
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[x for x in idx['datasets'] if x['id']!=DS]
known={r['id']:r for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
# Explicit topic-specific scope checks: raw historical claims retained separately.
rows=[
('battle-command-points','command points','The Wiki describes relative Command Points as a combat advantage and lists champion, flagship, research and crew upgrades. Do not equate Command Points with craft capacity or infer a universal damage-per-point formula; prior combat estimates are version- and scenario-specific.','combat.cp research.command_strength flagship.craft_capacity'),
('battle-light-vs-heavy-hurt','ship damage recovery','The Wiki distinguishes minor, major and destroyed ships. Recovery depends on the applicable repair mechanism and location. Instant repair, replacement, timers and module effects are not guaranteed. Consult current home-port recovery and War Frenzy conditions.','combat.repair combat.home_logistics combat.frenzy'),
('battle-reborn-truce','respawn protection','The Wiki describes home-port respawn and historical temporary protection. The claimed two-minute duration and universal protection from attacks or plunder are not verified. Check current status and restrictions before relying on protection.','territory.home_recall combat.home_logistics'),
('battle-counter-attacks','counter attacks','The Wiki describes defensive retaliation and focus fire. Its claimed defense-stat scaling is not confirmed as a general damage formula. Check current combat effects and the distinction between arena and fleet combat.','combat.stats arena.counterattack'),
('battle-styles-triangle','style advantage','The Wiki and existing combat reference describe Kinetic over Ion, Ion over Beam, Beam over Kinetic, with a favorable 5% damage modifier. Style is distinct from hull type. This is not a complete total-damage formula; check current client rules.','combat.counter'),
('battle-fleet-speed','fleet speed','The Wiki describes navigation, engines and research affecting travel. A universal slowest-escort rule and exact warp-speed formula are not established. Trade speed and combat movement can use different mechanics.','building.engine research.trade_engine combat.frenzy'),
('battle-targeting-rules','targeting','The Wiki describes fleet targeting and redirection during travel. Default nearest-target priority and current interception behavior are not established. Always follow applicable AOTA and Server #1130 rules.','combat.automation combat.pvp_strategy'),
('battle-rallies-deployment','rallies','The Wiki describes coordinated fleet deployment through rallies. Participation, cancellation, capacity and combat bonuses depend on the mode. Do not assume all participating fleets inherit every host statistic.','combat.rally guild.cancel_rally season.rally'),
('battle-strategic-retreat','retreat','The Wiki describes fleet retreat and recall in certain contexts. War Frenzy and other restrictions may block recall. Retreat does not guarantee avoidance of damage or losses.','combat.home_logistics combat.frenzy'),
('battle-fog-radar','radar','The Wiki describes scouting, visibility and scanning radar. Exact range, unlock, fog-clearing effects and detection rules are not verified. Check current exploration and travel mechanics.','explore.exploration_progress explore.travel'),
('alliance-founding-entry','alliance founding','The Wiki describes founding, applying and joining, including historical founding requirements. The quoted Energy Core level and currency fee are not guaranteed current. In-game membership differs from AOTA Discord verification.','guild.joining guild.recruitment'),
('alliance-assists-vouchers','guild help','The Wiki describes member help reducing timers and earning vouchers. Its percentage, minimum timer reduction and Liaison-linked cap are not confirmed as universal current values. Check the actual assistance and reward conditions.','economy.guild_earn economy.guild_speed guild.vouchers'),
('alliance-roles-hierarchy','alliance officers','The Wiki describes in-game officer permissions, not AOTA governance. Current port-war declaration permissions are documented separately for Chairman and Executive Manager. AOTA elects its own leader separately from game roles.','guild.recruitment territory.declaration guild.polls'),
('alliance-tactical-markers','map markers','The Wiki describes shared tactical markers and broadcasts. Exact placement permissions, visibility and interface controls may have changed. Check current guild logs and messages.','guild.logs social.mail'),
('alliance-shop-trading','alliance shop','The Wiki describes exchanging alliance vouchers for resources and hero-related items. Available stock, limits, currency and price depend on the actual shop; the archive does not guarantee current offers.','economy.guild_speed economy.guild_crew progression.guild_fragment_offer'),
('alliance-territory-ports','territory','The Wiki describes territory, ports and expansion benefits. Benefits depend on ownership and port type; do not assume every territory grants universal combat-stat bonuses.','territory.planet_benefits territory.star_trade territory.capacity'),
('alliance-starport-siege','port war','The Wiki describes port wars and protected windows. Existing documentation distinguishes declaration authority and prerequisite Planet Port in the target system, with separate first-level Planet Port conditions. Observe local diplomatic rules. Check actual event and protection status.','territory.declaration territory.battle territory.protection'),
('alliance-fortresses-garrisons','garrisons','The Wiki describes strategic defense and garrisons. Automatic reinforcement of all nearby allied bases is not established; garrison eligibility, leadership and defense effects depend on the mode.','territory.garrison warzone.garrison_leader warzone.defensive'),
('alliance-trade-defense','trade route event','The Wiki describes team participation and cargo defense in trade-route events. Exact eligibility, reward tables and schedules must be checked in the current event.','event.trade_route event.trade_chests'),
('alliance-technologies-tree','alliance research','The Wiki describes development and military research. Its 25 archived alliance research topics are not asserted to be the entire current tree. Check prerequisites, current costs and the applicable research branch.','research.guild_duel research.overview'),
('trade-cargo-expeditions','cargo expeditions','The Wiki describes merchant expeditions and cargo capacity. Compare actual payout, travel duration and attempts; longer distance does not establish a universal reward formula. Respect local trade protection rules.','trading.shipping trading.route_plan trading.cargo'),
('trade-routes-security','trade route safety','Historical claims of complete safety or triple rewards are not guaranteed. Check actual route conditions. AOTA and Server #1130 prohibit attacks on trade deliveries, in Trader Guild Hubs and near Ascendancy Shrines.','trading.route_plan territory.star_trade'),
('trade-piracy-vs-investment','trade investment','The Wiki describes historical commerce options. No fixed dividend or loot percentage is verified. AOTA and Server #1130 prohibit attacks on trade deliveries, in Trader Guild Hubs and near Ascendancy Shrines. Game mechanics do not override these rules.','trading.shipping trading.route_plan territory.star_trade'),
('trade-reputation-tiers','trade reputation','The Wiki describes five historical trade-reputation stages. Exact current labels, thresholds and rewards are not established. Reputation objectives and trader commissions are distinct.','trading.reputation account.missions'),
('trade-convoy-interception','convoy rules','The Wiki discusses historical convoy mechanics; current conditions and loot quantities are not established. AOTA and Server #1130 prohibit attacks on trade deliveries, in Trader Guild Hubs and near Ascendancy Shrines.','combat.frenzy trading.route_plan'),
('trade-guild-tariffs','trade tariffs','The Wiki describes historical commercial taxes and guild dividends. A universal automatic tax on all transactions, a specific rate or distribution formula is not confirmed. Distinguish current port income from historical tariff claims.','territory.star_trade daily.port'),
('trade-transport-optimization','freighter logistics','Cargo-capacity and travel-speed upgrades are distinct. Compare actual capacity, route duration and reward; no universal linear relation to profit or time is verified.','trading.cargo research.trade_engine research.cargo_stabilization'),
('trade-wandering-merchants','wandering merchants','The Wiki describes historical merchant offers. Merchant arrival, stock, price and refresh conditions are not guaranteed. Check the current shop and actual exchange requirements.','economy.supply trading.refresh'),
('crew-pioneer-vs-heroic','crew roles','The Wiki distinguishes Pioneers and Heroics, with roles for economy and combat. Its 51-member archived roster is not a current maximum. Check individual skills, assignment slots and scope.','crew.types crew.assignment crew.slots'),
('crew-production-facilities','crew production','The Wiki describes production facilities and Pioneer assignment. Benefits depend on room, role and individual skills. No universal production multiplier or exponential growth formula is established.','economy.farming crew.assignment building.energy_core'),
('crew-computing-nexus-stages','nexus stages','The source provides ten archived stages per combat style elsewhere in its Nexus data. These are historical tables, not a confirmed current maximum or exact adviser-slot unlock formula. Check current prerequisites and modules.','crew.slots crew.modules'),
('crew-heroic-adviser-slots','adviser slots','The Wiki describes assigning Heroic advisers to combat-related positions. Effects are specific to skills and assignment scope; do not assume every adviser affects every fleet.','crew.slots crew.assignment'),
('crew-training-manuals','crew promotion','The Wiki describes historical manuals and duplicate-based promotion. Exact crew promotion ingredients, quantities and present availability are not verified. Do not equate crew materials with Champion Training Manuals.','crew.modules crew.recruit'),
('crew-passive-talents-synergy','crew talents','The Wiki describes historical facility talent combinations. Individual skill scope, stacking and activation conditions require confirmation; no universal synergy or overclock multiplier is established.','crew.assignment crew.types'),
('crew-cabin-capacity','crew cabin','The Wiki claims capacity-related effects, but existing Crew Cabin documentation describes a construction-time reduction in seconds. Crew adviser slots are a separate mechanic. Do not infer a cabin capacity formula or 51-slot maximum.','building.crew_cabins crew.slots'),
('base-energy-core-priority','energy core','The Wiki describes Energy Core facility gates. Historical founding requirements are not verified; existing documentation describes later progression with Fusion and a fourth queue at level 33. Check the current level cap and facility prerequisites.','building.energy_core building.fourth_queue progression.level_cap'),
('base-construction-speedups','construction speed','The Wiki describes a historical reciprocal speed formula. Its exact formula and temporary buff values are not verified. Distinguish speed bonuses, percentage time reductions and the flat seconds deducted by Crew Cabins.','research.speed building.crew_cabins'),
('base-shipyards-production','shipyard production','The Wiki Codex describes T1 to T3, an incomplete historical overview. Existing and other export records include higher tiers through T7. Unlock research, shipyard capacity and per-craft production costs are distinct. Check current prerequisites.','research.shipyard_tech research.t7'),
('base-warehouse-protection','warehouse safety','The Wiki describes historical protected storage. Universal plunder immunity is not established; production-room storage capacity differs from protected inventory. Check actual client protection conditions.','economy.farming economy.inventory'),
('base-research-laboratory','research laboratory','The export lists 17 personal research topics, not a complete current tree. Existing research documentation includes a substantially larger tree and further branches. No single research priority is optimal for every player or game version.','research.overview'),
('prog-ascendancy-shrines','ascendancy shrines','The Wiki describes shrine exploration and rewards. Blueprint or item rewards can vary; no guaranteed drop is established. AOTA and Server #1130 prohibit attacks near Ascendancy Shrines.','explore.shrine_loot explore.shrine_modules'),
('prog-resource-gathering','resource gathering','The Wiki describes historical mining and surveying. Exact depletion, respawn or completion-bonus formulas are not verified; planetary survey achievements and mining are different activities.','economy.farming explore.planet_survey'),
('prog-seasonal-events','seasonal events','The Wiki describes seasonal events and milestones. Historical event names, cycles and rewards do not establish future schedules or current eligibility. Consult current announcements and event calendar.','event.blackout event.kaboom event.arms'),
('prog-daily-weekly-rhythm','daily checklist','The Wiki recommends collecting earned rewards, trade, research, construction and AP use. Its fixed daily guild-help target is not guaranteed. Adapt the checklist to actual event windows and current limits.','daily.routine economy.guild_earn'),
('prog-cross-server-war','cross server migration','The Wiki describes inter-server progression and migration. Existing records document eligibility, event windows and historical season restrictions; unrestricted migration or transfers from Season 1 to Season 2 are not established. Check current event rules.','migration.eligibility migration.season_restriction event.dominion_s2'),
]
assert [r[0] for r in rows]==[r['id'] for r in d['topics']]
records=[]
for i,(key,alias,detail,refs) in enumerate(rows):
    r=d['topics'][i]
    compared=refs.split()
    missing=[k for k in compared if k not in known]
    if missing: print('Unmatched comparison IDs:',key,missing)
    compared=[k for k in compared if k in known]
    assert compared
    records.append({'id':'fgfwiki.codex.'+key.replace('-','_'),'kind':'fgf_wiki_reference','name':'FGF Wiki codex — '+r['title'],
    'aliases':['wiki codex '+alias],'verification':'community_unverified','server_verified':False,
    'sources':['fgf_wiki','archive'],
    'detail':detail+' Historical reference, possibly from an earlier game version. Source: '+CREDIT+'. Snapshot '+DATE+'.',
    'provenance':{'source':'FGF Wiki','credit':CREDIT,'generated_at':'2026-12-24T17:58:39.655Z',
    'language':'en','archive_sha256':SHA,'archive_file':'fgf-wiki-data/en/domains/codex.json','record_path':f'/topics/{i}',
    'scope':'Historical source; not live-verified on Server #1130; does not supersede existing verified records or local rules.',
    'compared_existing_records':compared},'source_record':r})
assert len(records)==45 and not set(known).intersection(r['id'] for r in records)
dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':DS,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
'status':'staging_supplement','scope':'45 source-qualified historical Codex topics in six categories; discrepancies may reflect version changes. Existing data and local rules preserved.',
'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},'records':records}
write(ROOT/'extended'/(DS+'.json'),dataset)
idx['datasets']=prior+[{'id':DS,'url':RAW+DS+'.json','topic':'FGF Wiki historical Galactic Codex topics','entities':[],'rules':[]}]
idx['catalog_version']='0.43.0';idx['updated_at']=DATE
write(idxp,idx)
print('Prepared',len(records),'Codex topics.')
