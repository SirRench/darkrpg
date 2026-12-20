scoreboard objectives add darkrpg.state dummy
scoreboard objectives add darkrpg.season dummy
scoreboard players set #one darkrpg.state 1
scoreboard players set #two darkrpg.state 2
scoreboard players set #three darkrpg.state 3
scoreboard players set #five darkrpg.state 5
scoreboard players set #eight darkrpg.state 8
scoreboard players set #twelve darkrpg.state 12
execute unless score #base_y darkrpg.state matches -2147483648..2147483647 run scoreboard players set #base_y darkrpg.state -1
execute unless score #init_done darkrpg.state matches -2147483648..2147483647 run scoreboard players set #init_done darkrpg.state 0
execute unless score #built_hub darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_hub darkrpg.state 0
scoreboard players set #timer darkrpg.state 0
scoreboard players set #parity darkrpg.state 0
worldborder center 0 0
worldborder set 10000
worldborder warning distance 25
worldborder damage buffer 8
worldborder damage amount 0.4
scoreboard objectives add darkrpg.story dummy
scoreboard players set #season_prev darkrpg.season -1
scoreboard players set #chapter darkrpg.story 0
scoreboard objectives add darkrpg.kills_villager minecraft.killed:minecraft.villager
scoreboard objectives add darkrpg.kills_guard minecraft.killed:guardvillagers.guard
scoreboard objectives add darkrpg.wanted dummy
scoreboard players set #last_day darkrpg.state 0
scoreboard objectives add darkrpg.temp dummy
scoreboard objectives add darkrpg.sleep minecraft.custom:minecraft.sleep_in_bed
scoreboard objectives add darkrpg.kills_hunter minecraft.killed:minecraft.vindicator
scoreboard players set #nine darkrpg.state 9
scoreboard players set #ten darkrpg.state 10
scoreboard players set #fifteen darkrpg.state 15
scoreboard objectives add darkrpg.guild_rank dummy
scoreboard objectives add darkrpg.rank_seen dummy
scoreboard players set #event_timer darkrpg.state 0
scoreboard objectives add darkrpg.zone dummy
scoreboard objectives add darkrpg.zone_seen dummy
scoreboard objectives add darkrpg.rep_north dummy
scoreboard objectives add darkrpg.rep_east dummy
scoreboard objectives add darkrpg.rep_west dummy
execute unless score #built_north darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_north darkrpg.state 0
execute unless score #built_east darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_east darkrpg.state 0
execute unless score #built_west darkrpg.state matches -2147483648..2147483647 run scoreboard players set #built_west darkrpg.state 0
execute unless score #ws_north darkrpg.state matches -2147483648..2147483647 run scoreboard players set #ws_north darkrpg.state 0
execute unless score #ws_east darkrpg.state matches -2147483648..2147483647 run scoreboard players set #ws_east darkrpg.state 0
execute unless score #ws_west darkrpg.state matches -2147483648..2147483647 run scoreboard players set #ws_west darkrpg.state 0
execute unless score #cap_fb_north darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_north darkrpg.state 0
execute unless score #cap_fb_east darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_east darkrpg.state 0
execute unless score #cap_fb_west darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_west darkrpg.state 0
execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -2000 192 -1936
execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -1920 192 -1856
execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -1840 192 -1776
execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -1760 192 -1696
execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -1680 192 -1616
execute if score #built_east darkrpg.state matches 2 run forceload remove 1600 -192 1984 -128
execute if score #built_east darkrpg.state matches 2 run forceload remove 1600 -112 1984 -48
execute if score #built_east darkrpg.state matches 2 run forceload remove 1600 -32 1984 32
execute if score #built_east darkrpg.state matches 2 run forceload remove 1600 48 1984 112
execute if score #built_east darkrpg.state matches 2 run forceload remove 1600 128 1984 192
execute if score #built_west darkrpg.state matches 2 run forceload remove -2000 -192 -1616 -128
execute if score #built_west darkrpg.state matches 2 run forceload remove -2000 -112 -1616 -48
execute if score #built_west darkrpg.state matches 2 run forceload remove -2000 -32 -1616 32
execute if score #built_west darkrpg.state matches 2 run forceload remove -2000 48 -1616 112
execute if score #built_west darkrpg.state matches 2 run forceload remove -2000 128 -1616 192
execute if score #built_north darkrpg.state matches 2 run kill @e[tag=cap_probe_north]
execute if score #built_east darkrpg.state matches 2 run kill @e[tag=cap_probe_east]
execute if score #built_west darkrpg.state matches 2 run kill @e[tag=cap_probe_west]
execute if score #built_north darkrpg.state matches 2 run scoreboard players set #built_north darkrpg.state 0
execute if score #built_east darkrpg.state matches 2 run scoreboard players set #built_east darkrpg.state 0
execute if score #built_west darkrpg.state matches 2 run scoreboard players set #built_west darkrpg.state 0
scoreboard objectives add darkrpg.hud dummy
scoreboard objectives modify darkrpg.hud displayname {"text":"Гильдия","color":"gold"}
scoreboard objectives setdisplay sidebar darkrpg.hud
scoreboard players reset #hud_temp darkrpg.hud
scoreboard players reset #hud_left darkrpg.hud
scoreboard players reset Зима·тепло darkrpg.hud
scoreboard players reset Зима·прохладно darkrpg.hud
scoreboard players reset Зима·зябко darkrpg.hud
scoreboard players reset Зима·холодно darkrpg.hud
scoreboard players reset Зима·переохлаждение darkrpg.hud
scoreboard players reset Весна·тепло darkrpg.hud
scoreboard players reset Весна·прохладно darkrpg.hud
scoreboard players reset Весна·зябко darkrpg.hud
scoreboard players reset Весна·холодно darkrpg.hud
scoreboard players reset Весна·переохлаждение darkrpg.hud
scoreboard players reset Лето·тепло darkrpg.hud
scoreboard players reset Лето·прохладно darkrpg.hud
scoreboard players reset Лето·зябко darkrpg.hud
scoreboard players reset Лето·холодно darkrpg.hud
scoreboard players reset Лето·переохлаждение darkrpg.hud
scoreboard players reset Осень·тепло darkrpg.hud
scoreboard players reset Осень·прохладно darkrpg.hud
scoreboard players reset Осень·зябко darkrpg.hud
scoreboard players reset Осень·холодно darkrpg.hud
scoreboard players reset Осень·переохлаждение darkrpg.hud
scoreboard objectives add darkrpg.chest_open minecraft.custom:minecraft.open_chest
scoreboard objectives add darkrpg.chest_seen dummy
scoreboard players set #sixtyfour darkrpg.state 64
scoreboard players set #eightyone darkrpg.state 81
scoreboard objectives add darkrpg.cd_buyer dummy
scoreboard objectives add darkrpg.cd_bounty dummy
scoreboard objectives add darkrpg.cd_theft dummy
scoreboard objectives add darkrpg.jail dummy
scoreboard objectives add darkrpg.capzone dummy
