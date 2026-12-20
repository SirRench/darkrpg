scoreboard players set #timer darkrpg.state 0
scoreboard players operation #parity darkrpg.state += #one darkrpg.state
scoreboard players operation #parity darkrpg.state %= #two darkrpg.state
execute store result score #day darkrpg.state run time query day
scoreboard players operation #sub darkrpg.state = #day darkrpg.state
scoreboard players operation #sub darkrpg.state /= #five darkrpg.state
scoreboard players operation #sub darkrpg.state += #nine darkrpg.state
scoreboard players operation #sub darkrpg.state %= #twelve darkrpg.state
scoreboard players operation #season darkrpg.season = #sub darkrpg.state
scoreboard players operation #season darkrpg.season /= #three darkrpg.state
execute unless score #season_prev darkrpg.season = #season darkrpg.season run function darkrpg:systems/season_announce
execute as @a at @s run function darkrpg:systems/hud
execute as @a[scores={darkrpg.kills_villager=1..}] run function darkrpg:crime/kill_villager
execute as @a[scores={darkrpg.kills_guard=1..}] run function darkrpg:crime/kill_guard
execute as @a[scores={darkrpg.kills_hunter=1..}] run function darkrpg:crime/kill_hunter
execute unless score #last_day darkrpg.state = #day darkrpg.state run function darkrpg:crime/day_change
execute as @a at @s run function darkrpg:crime/bounty_tick
scoreboard players add @a darkrpg.chest_seen 0
execute as @a[scores={darkrpg.chest_open=1..}] at @s unless score @s darkrpg.chest_open = @s darkrpg.chest_seen run function darkrpg:crime/theft_check
execute as @a at @s run function darkrpg:npc/elder_tick
execute as @a[scores={darkrpg.sleep=1..}] at @s run function darkrpg:housing/rent
scoreboard players add @a darkrpg.guild_rank 0
scoreboard players add @a darkrpg.wanted 0
scoreboard players add @a darkrpg.rank_seen 0
execute as @a unless score @s darkrpg.guild_rank = @s darkrpg.rank_seen run function darkrpg:story/rank_notify
scoreboard players add #event_timer darkrpg.state 1
execute if score #event_timer darkrpg.state matches 900.. as @a at @s if dimension minecraft:overworld run function darkrpg:events/try
scoreboard players add @a darkrpg.zone 0
scoreboard players add @a darkrpg.zone_seen 0
function darkrpg:kingdom/zone_scan
execute as @a unless score @s darkrpg.zone = @s darkrpg.zone_seen run function darkrpg:kingdom/enter
execute as @a at @s run function darkrpg:capitals/tick
execute as @a at @s if dimension minecraft:the_end unless entity @s[tag=darkrpg_finale_done] if score @s darkrpg.guild_rank matches 4.. run function darkrpg:story/finale_end
execute as @a at @s if dimension minecraft:overworld if score @s darkrpg.zone matches 1 if score @s darkrpg.rep_north matches 3.. if score @s darkrpg.guild_rank matches 2.. unless entity @s[tag=darkrpg_north_done] run function darkrpg:story/north_finale
scoreboard players remove @a[scores={darkrpg.cd_buyer=1..}] darkrpg.cd_buyer 1
scoreboard players remove @a[scores={darkrpg.cd_bounty=1..}] darkrpg.cd_bounty 1
scoreboard players remove @a[scores={darkrpg.cd_theft=1..}] darkrpg.cd_theft 1
execute as @a[tag=darkrpg.newcomer] at @s run function darkrpg:camp/locate
execute as @a[tag=darkrpg_jailed] unless score @s darkrpg.jail matches -2147483648..2147483647 run scoreboard players set @s darkrpg.jail 1
scoreboard players remove @a[tag=darkrpg_jailed,scores={darkrpg.jail=1..}] darkrpg.jail 1
execute as @a[tag=darkrpg_jailed,scores={darkrpg.jail=..0}] at @e[tag=darkrpg_jail_spot,limit=1] run function darkrpg:crime/release
execute as @a[tag=darkrpg_jailed] run effect give @s minecraft:mining_fatigue 3 4 true
execute as @e[tag=darkrpg_service_npc,tag=!darkrpg_service_v3] run kill @s
execute at @e[tag=darkrpg_camp,limit=1] unless entity @e[tag=darkrpg_service_npc,distance=..48] run function darkrpg:services/setup
execute as @a at @s run function darkrpg:buyer/tick
function darkrpg:guild/migrate
function darkrpg:guild/ensure
execute at @e[tag=darkrpg_camp,limit=1] unless entity @e[tag=darkrpg_buyer] run function darkrpg:buyer/setup
