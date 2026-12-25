tag @s remove darkrpg_event_base
tag @s remove darkrpg_event_ok
tag @s remove darkrpg_event_caravan_ok
execute if score @s darkrpg.play_age matches 5.. unless entity @s[gamemode=creative] unless entity @s[gamemode=spectator] unless entity @s[nbt={Sleeping:1b}] run tag @s add darkrpg_event_base
execute if entity @s[tag=darkrpg_event_base] unless entity @e[tag=darkrpg_event] unless score @s darkrpg.calm matches 1.. unless entity @e[tag=darkrpg_camp,distance=..64] run tag @s add darkrpg_event_ok
execute if entity @s[tag=darkrpg_event_base] unless entity @e[tag=darkrpg_event] unless entity @e[tag=darkrpg_camp,distance=..48] run tag @s add darkrpg_event_caravan_ok
execute store result score #tod darkrpg.temp run time query daytime
execute if entity @s[tag=darkrpg_event_caravan_ok] if score #tod darkrpg.temp matches 2000..11000 if score #event_timer darkrpg.state matches 1200.. at @s run function darkrpg:events/caravan
execute if entity @s[tag=darkrpg_event_ok] if score #tod darkrpg.temp matches 13000..23000 if score @s darkrpg.story matches 1 if score #event_timer darkrpg.state matches 1650.. at @s run function darkrpg:events/stage1
execute if entity @s[tag=darkrpg_event_ok] if score #tod darkrpg.temp matches 13000..23000 if score @s darkrpg.story matches 2 if score #event_timer darkrpg.state matches 1350.. at @s run function darkrpg:events/stage2
execute if entity @s[tag=darkrpg_event_ok] if score #tod darkrpg.temp matches 13000..23000 if score @s darkrpg.story matches 3 if score #event_timer darkrpg.state matches 1050.. at @s run function darkrpg:events/stage3
execute if entity @s[tag=darkrpg_event_ok] if score #tod darkrpg.temp matches 13000..23000 if score @s darkrpg.story matches 4 if score #event_timer darkrpg.state matches 810.. at @s run function darkrpg:events/stage4
execute if entity @s[tag=darkrpg_event_ok] if score #tod darkrpg.temp matches 13000..23000 if score @s darkrpg.story matches 5 if score #event_timer darkrpg.state matches 660.. at @s run function darkrpg:events/stage5
tag @s remove darkrpg_event_base
tag @s remove darkrpg_event_ok
tag @s remove darkrpg_event_caravan_ok
