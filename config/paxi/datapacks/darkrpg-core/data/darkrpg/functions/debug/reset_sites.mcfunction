scoreboard players set #built_hub darkrpg.state 0
kill @e[type=minecraft:marker,tag=darkrpg_site]
kill @e[tag=darkrpg_probe_hub]
tellraw @s [{"text":"[DarkRPG] ","color":"gold"},{"text":"Флаг хаба сброшен. /function darkrpg:build/hub/start","color":"gray"}]
