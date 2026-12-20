execute at @e[tag=darkrpg_camp_npc_2,limit=1] run easy_npc preset import_new data darkrpg:easy_npc/preset/guild_veteran.npc.snbt ~ ~ ~
execute if entity @e[tag=darkrpg_camp_npc_2,limit=1] run tellraw @a [{"text": "[Гильдия] ", "color": "gold"}, {"text": "В лагерь вернулся ветеран гильдии.", "color": "gray"}]
kill @e[tag=darkrpg_camp_npc_2]
