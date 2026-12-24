#!/usr/bin/env python3
"""Historical events and news only; never publish them to the live calendar/feed."""
import json,hashlib,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATE='2026-12-24'
SHA='d72c8d45b421479ba94edf56fd7bf566fe89161335ba82ebd640f28de7c12ab8'
ARCH=ROOT/'sources/fgf-wiki'/DATE/'fgf-wiki-data-export.zip'
BASE='https://github.com/byrakispaul-hue/ATHENA-Knowledge-Base'
CREDIT='FGF Wiki (HawkEye and the original community contributors)'
assert hashlib.sha256(ARCH.read_bytes()).hexdigest()==SHA
def read(p):return json.loads(p.read_bytes())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
idxp=ROOT/'extended/index.json';idx=read(idxp)
prior=[x for x in idx['datasets'] if x['id'] not in ('fgf-wiki-events','fgf-wiki-news')]
known={r['id']:r for row in prior for r in read(ROOT/'extended'/(row['id']+'.json'))['records']}
# Archive material can describe earlier rule variants; do not activate calendars, rewards, or future claims.
events=[
('operation_blackout','operation blackout','Operation Blackout','The archived event describes Tithe Collector NPC fleets, Collector Orders and United Tithe Fleets. Duration, spawn requirements, ranking and rewards depend on the actual event. The commentary on currencies is a historical player observation, not a universal economy rule.','event.blackout event.blackout_loot'),
('kaboom','kaboom robots','KABOOM, ROBOTS','Historical ground combat event: waves of robots and area-of-effect skills. The archived 100-kill goal, 48-hour duration and team recommendations are not verified for the current cycle. Inspect objectives and actual roster skills.','event.kaboom ground.waves ground.squad'),
('arms_race','arms race','Arms Race','Historical guild challenge against Drill Cruisers with up to five waves in the archive. Check current scoring, eligibility, timing and Guild Voucher rewards before participating.','event.arms guild.vouchers'),
('battle_trial','battle trial','Battle Trial','Historical individual challenge with combat stages and rewards. The archive describes a 48-hour event, not guaranteed current. Check the actual stage, attempt conditions, reward tiers and champion progression requirements.','event.trial progression.battle_trial_rewards'),
('calamity','calamity befalls','Calamity Befalls','Historical server-wide damage challenge with repeated rounds and potential Cocoon fragments and Component Modules. Archived round counts and reset-relative intervals are not a current timetable; reward tables can vary.','event.calamity'),
('crime_hunt','crime hunt','Crime Hunt','Historical individual tasks and Jodie Beart fragment/speedup rewards. The source daily reward estimate, duration and task limits are not verified current. Consult live event conditions.','event.crime'),
('starry_recruitment','starry recruitment','Starry Recruitment','Historical recruitment promotion with possible Evan Rogers and Killer Bee fragments and a reported free daily option. Check the current pool, milestones, eligibility and limits; no guaranteed availability or purchase advice.','recruit.starry_pool recruit.starry_milestones recruit.pity'),
('shadowfront','shadowfront','Shadowfront','Historical cross-server guild and individual event focused on Vault occupation. Existing rules distinguish guild/player eligibility, battlefield capacity, non-destruction mechanics and version-specific updates. Do not infer current schedule, point tables or repair rules from the archive alone.','event.shadow_eligibility event.shadow_battle event.shadow_patch'),
('gvg','guild versus guild','Guild vs Guild','Historical Guild Duel/territory-event overview and scoring advice. The source mixes duel and invasion terminology; current Commerce Guild Duel scoring, eligibility and phases should be checked separately. Do not reuse archived battle hours or reward thresholds. AOTA and Server #1130 prohibit attacks on player trade deliveries, Trader Guild Hubs and near Ascendancy Shrines.','event.duel event.duel_stand duel.league_tasks'),
('top100_traders','top 100 galactic traders','Top 100 Galactic Traders','Historical seven-day development/showdown format and Gram blueprint rewards. Other records describe Dominion Warzone and Season 2 event changes. Do not claim this format is active, universally replaced, or has fixed future schedules or reward quantities.','event.top100 event.top100_s2 event.dominion'),
('dominance','paths to dominance','Paths to Dominance','Historical fortress-conquest event involving Xarnas in the archived scenario. Different season maps, progression and regional rules may change eligibility, fortress location and schedule. Follow the actual event and alliance authorization.','event.dominance season.map'),
('dominion_war_zone','dominion warzone','Dominion Warzone','Historical server-versus-server event: preparation, battle and results phases. Existing records distinguish Season 1 and Season 2, cross-server entry, stronghold effects and loss compensation. Archived weekly progression, entry thresholds, compensation rates and schedules do not establish current #1130 availability.','event.dominion event.dominion_s2 event.dominion_compensation warzone.battle_entry'),
('united_frontline','united frontline','United Frontline','The archive marks the cross-server cooperative Immortal Ascendancy Shrine event as suspended and describes earlier test schedules and requirements. This is a historical status, not proof it remains suspended today. Do not announce a recurrence or active event without current evidence.','event.frontline event.frontline_tests'),
('mothers_day','tender letters mothers day','Tender Letters — Mother’s Day','Archived limited event for May 6–14, 2026; quests, Fragrance Points, flowers and cosmetic rewards are described. That window is historical, not a future calendar entry. Check actual availability and settlement before using event currencies.','limited.tender_letters limited.tender_conversion'),
('childrens_day','interstellar fairytale childrens day','Children’s Day — Interstellar Fairytale','Archived limited event for May 26–June 8, 2026; park activities, mini-games and cosmetic token exchanges are described. These dates and reward/settlement rules do not establish a current event.','limited.interstellar_fairytale limited.fairytale_tokens'),
('trade_route_defense','trade route defense','Trade Route Defense','Historical cooperative defense event with successive NPC waves and possible Opportunity blueprints. Check current event phases and rewards; the archived five-day cadence is not a verified upcoming schedule. Local rules protecting regular player trade deliveries and hubs still apply.','event.trade_route event.trade_chests'),
('commerce_guild_duel_league','commerce guild duel league','Commerce Guild Duel League','Archive describes a July 6, 2026 start of one-month testing on qualifying servers, with league ranks and performance rewards. Existing records document later league access and tasks. Do not reuse initial test dates, thresholds or reward cutoffs as current conditions.','duel.league_access duel.league_tasks duel.league_rewards'),
('galaxy_cup_carnival','galaxy cup carnival','Galaxy Cup Carnival','Historical July 2026 festival with Galaxy Cup Sprint, Golden Ball Coins and limited rewards. The archived event status, shop exchanges and token expiry do not establish a current or future event.','limited.galaxy_cup limited.galaxy_cup_sprint limited.galaxy_cup_shop'),
]
news=[
('editorial-the-great-recycling','great recycling editorial','The Great Recycling — editorial','HawkEye’s September 2026 opinion article criticizes repetitive event structures, monetization, delay of features and server activity. These are the author’s historical assessments, not independently established claims, official announcements or current server statistics.','event.dominion event.duel event.frontline','editorial_opinion'),
('creator-program-departure','creator program departure','FGF Wiki creator program departure','August 21, 2026 first-person statement by HawkEye explaining the decision to end the content creator agreement with FunPlus and discussing needs of community creators. It is an attributed historical statement, not an announcement on behalf of the publisher or proof of a current program status.','','author_statement'),
('stella-exclusive-leaks','july august leaks','July/August preview and leaks','July 12, 2026 article attributed to Stella reports expected exclusive weapons, level-35 expansion and Guild Ruins timing. These were preliminary claims and dates may have changed. Prefer later developer-documented releases for current mechanics. No prediction of upcoming features from this archive.','building.energy_core building.fourth_queue weapon.exclusive_unlock','historical_preview'),
('season2-complete-map-reveal','season 2 complete map reveal','Season 2 full star map reveal','July 11, 2026 historical preview of Siwenna star map and seasonal defense buildings, Shield Tower and Ore Refinery. Later season records describe actual rollout and settlement; verify current #1130 phase rather than relying on early previews.','season.map season.buildings season.rollout season.settlement_map','historical_preview'),
('season2-new-map','season 2 map sneak peek','Season 2 new map preview','June 28, 2026 preview of Border/Core regions, Magnetic Storms, defense infrastructure and occupation points. It was preliminary; later documentation may amend unlocks, progression and settlement.','season.map season.storm season.occupation season.rollout','historical_preview'),
('magnetic-resistance','magnetic storm resistance','Magnetic Storm Resistance preview','June 21, 2026 preview of fleet Resistance, seasonal buildings and solo/rally comparisons. Existing season documentation also includes later balance changes and settlement removal of Resistance. Check the live season and do not infer universal damage percentages.','season.storm season.rally season.buildings season.settlement_map','historical_preview'),
('star-of-the-guild','star of the guild','Star of the Guild preview','June 21, 2026 article describes a planned June 28 launch for servers 1–16 and proposed guild qualification, activity rewards and Honorable Trader appointment. It does not confirm availability or weekly qualification on #1130.','guild.rankings guild.recruitment','historical_preview'),
('migration','migration wave 3','Server Migration Wave 3','June 23, 2026 article describes the historical June 30–July 6 wave for servers 1049–1088. This does not include #1130 and cannot establish eligibility today. Use current migration stage, capacity, season restrictions and official announcements.','migration.windows migration.eligibility migration.season_restriction migration.nov_wave','historical_announcement'),
('dev-roadmap-mid-2026','mid 2026 roadmap','Developer Roadmap — Mid 2026','July 7, 2026 roadmap summary described projected season and feature development, explicitly subject to change. Its expected times were not confirmed release dates. Prefer subsequent documented rollout dates and current announcements.','season.rollout season.overview','historical_preview'),
('celestial-transmission-july-14-2026','celestial transmission july 14','Celestial Transmission — July 14, 2026','July 13, 2026 article described next-day maintenance, Heroic crew Rue Corintha and previews of Eva’s Stellar Edict and Aliya’s Glimmer Oathkeeper. The maintenance date and planned availability are historical; check actual current weapon and crew records, not an upcoming downtime.','crew.rue weapon.stellar weapon.glimmer weapon.exclusive_unlock','historical_announcement'),
('recruitment-creators-september-2026','creator recruitment september 2026','FGF Wiki creator recruitment — September 2026','September 5, 2026 historical announcement by HawkEye inviting creator applications with a stated September 30 deadline. It is not a current recruitment invitation. Historic site traffic claims are self-reported and do not establish current metrics. No current contacts or applications inferred.','','historical_announcement'),
('valor-arena-math-trap','valor arena scoring editorial','Valor Arena scoring — editorial','September 23, 2026 opinion and sample analysis questions Arena scoring asymmetry, ticket prices and guild leaderboard incentives. The examples and proposed alternatives are the author’s historic observations, not universal scoring formulas or current verified prices. Check current match logs and Valor rules.','arena.valor_match arena.valor_cycle arena.settlement','editorial_opinion'),
]
with zipfile.ZipFile(ARCH) as z:
    assert z.testzip() is None
    for domain,rows in [('events',events),('news',news)]:
        ds='fgf-wiki-'+domain
        en,fr=[json.loads(z.read(f'fgf-wiki-data/{l}/domains/{domain}.json')) for l in ('en','fr')]
        assert [x['id'] for x in en]==[x['id'] for x in fr]==[x[0] for x in rows]
        for l,v in [('en',en),('fr',fr)]:
            assert json.loads(z.read(f'fgf-wiki-data/{l}/all.json'))['domains'][domain]==v
        records=[]
        for i,row in enumerate(rows):
            key,alias,title,detail,refs=row[:5];r=en[i]
            compared=refs.split();assert not set(compared)-known.keys(),(key,set(compared)-known.keys())
            credit=CREDIT
            if r.get('credit'):credit+='; '+r['credit']
            # No duplication of full source articles, original objects are retained in the authorized EN/FR ZIP.
            date=r.get('publishDate')
            date_text='Published '+date[:10]+'. ' if date else 'Publication date not supplied. '
            category='event' if domain=='events' else 'news'
            typ='historical_event' if domain=='events' else row[5]
            records.append({'id':'fgfwiki.'+category+'.'+key.replace('-','_'),'kind':'fgf_wiki_reference',
                'name':'FGF Wiki '+category+' — '+title,'aliases':['wiki '+category+' '+alias],
                'verification':'community_unverified','server_verified':False,'sources':['fgf_wiki','archive'],
                'detail':detail+' Historical reference only; not a current event or announcement. '+date_text+'Source: '+credit+'. Snapshot '+DATE+'.',
                'provenance':{'source':'FGF Wiki','credit':credit,'archive_sha256':SHA,'generated_at':'2026-12-24T17:58:39.655Z',
                    'language':'en','archive_file':f'fgf-wiki-data/en/domains/{domain}.json','record_path':f'/{i}',
                    'original_title':r['title'],'published_at':date,'compared_existing_records':compared},
                'archive_metadata':{'type':typ,'reported_cycle':r.get('cycle'),'reported_status':r.get('status'),
                    'current_status':'not_verified','calendar_publish':False,'feed_publish':False}})
        assert not set(known).intersection(r['id'] for r in records)
        assert all(len(r['detail'])<1000 for r in records)
        dataset={'schema_version':'1.0.0','dataset_version':'0.1.0','dataset':ds,'game':'Foundation: Galactic Frontier','language':'en','updated_at':DATE,
          'status':'staging_supplement','scope':'Historical archival reference only. Never feed into calendar, live status or announcements; editorials are opinions, previews are not confirmed releases.',
          'verification_labels':{'community_unverified':'Community source evidence; not verified on current Server #1130.'},
          'sources':{'fgf_wiki':{'title':'FGF Wiki, HawkEye and community contributors','url':'https://fgfwiki.com/en/home'},'archive':{'title':'FGF Wiki export and attribution','url':BASE+'/blob/main/sources/fgf-wiki/2026-12-24/ATTRIBUTION.md'}},'records':records}
        write(ROOT/'extended'/(ds+'.json'),dataset)
        prior.append({'id':ds,'url':'https://raw.githubusercontent.com/byrakispaul-hue/ATHENA-Knowledge-Base/main/extended/'+ds+'.json','topic':'FGF Wiki historical '+domain,'entities':[],'rules':[]})
        print(ds,len(records))
idx['datasets']=prior;idx['catalog_version']='0.45.0';idx['updated_at']=DATE
write(idxp,idx)
