execute at @e[tag=darkrpg_camp_npc_1,limit=1] run easy_npc preset import_new data darkrpg:easy_npc/preset/guild_courier.npc.snbt ~ ~ ~
execute if entity @e[tag=darkrpg_camp_npc_1,limit=1] run tellraw @a [{"text": "[Гильдия] ", "color": "gold"}, {"text": "Гонец гильдии пришёл в лагерь. Гильдия делает первый шаг к возрождению.", "color": "gray"}]
kill @e[tag=darkrpg_camp_npc_1]
