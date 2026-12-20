scoreboard players operation @s darkrpg.chest_seen = @s darkrpg.chest_open
execute unless score @s darkrpg.cd_theft matches 1.. unless entity @e[tag=darkrpg_camp,distance=..32] if entity @e[type=minecraft:villager,distance=..32,tag=!darkrpg_service_npc] run function darkrpg:crime/theft_caught
