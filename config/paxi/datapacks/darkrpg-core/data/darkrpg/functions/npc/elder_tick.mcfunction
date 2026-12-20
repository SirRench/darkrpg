execute as @e[tag=darkrpg_herald,type=minecraft:villager] run kill @s
execute if entity @e[type=minecraft:villager,distance=..28,tag=!darkrpg_service_npc,tag=!darkrpg_cap_trader] unless entity @e[type=easy_npc:humanoid,distance=..80] run function darkrpg:npc/spawn_herald
