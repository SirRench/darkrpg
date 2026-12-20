execute store result score #tod darkrpg.temp run time query daytime
execute if score #event_timer darkrpg.state matches 900.. if score #tod darkrpg.temp matches 13000..23000 if entity @e[type=minecraft:villager,distance=..36,tag=!darkrpg_service_npc] run function darkrpg:events/undead
execute if score #event_timer darkrpg.state matches 900.. if score #tod darkrpg.temp matches 13000..23000 unless entity @e[type=minecraft:villager,distance=..36,tag=!darkrpg_service_npc] run function darkrpg:events/night_wild
execute if score #event_timer darkrpg.state matches 900.. if score #tod darkrpg.temp matches 2000..11000 run function darkrpg:events/caravan
