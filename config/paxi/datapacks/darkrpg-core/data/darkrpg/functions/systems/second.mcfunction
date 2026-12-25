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
function darkrpg:systems/first_days
scoreboard players add @a darkrpg.story 0
scoreboard players add @a darkrpg.deaths 0
scoreboard players add @a darkrpg.deaths_seen 0
scoreboard players add @a darkrpg.calm 0
execute as @a unless score @s darkrpg.deaths = @s darkrpg.deaths_seen run function darkrpg:events/on_death
scoreboard players remove @a[scores={darkrpg.calm=20..}] darkrpg.calm 20
execute as @a[scores={darkrpg.calm=1..19}] run scoreboard players set @s darkrpg.calm 0
scoreboard players add #event_timer darkrpg.state 1
execute as @a at @s if dimension minecraft:overworld run function darkrpg:events/try
execute as @a at @s run function darkrpg:systems/hostile_tally
execute as @a at @s run function darkrpg:systems/iceandfire_scan
scoreboard players remove @a[scores={darkrpg.cd_buyer=1..}] darkrpg.cd_buyer 1
scoreboard players remove @a[scores={darkrpg.cd_dragon=1..}] darkrpg.cd_dragon 1
execute as @a[tag=darkrpg.newcomer] at @s run function darkrpg:camp/locate
execute as @a at @s if dimension minecraft:overworld unless entity @s[gamemode=creative] unless entity @s[gamemode=spectator] run function darkrpg:systems/dragon_warn
execute as @e[tag=darkrpg_service_npc] run kill @s
execute at @e[tag=darkrpg_camp,limit=1] run function darkrpg:services/tick
execute as @a at @s run function darkrpg:buyer/tick
execute at @e[tag=darkrpg_camp,limit=1] if score #buyer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_buyer] run function darkrpg:buyer/setup
execute at @e[tag=darkrpg_camp,limit=1] if score #buyer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_buyer_npc] run function darkrpg:buyer/spawn_villager
