execute at @e[tag=darkrpg_camp_npc_3,limit=1] run easy_npc preset import_new data darkrpg:easy_npc/preset/guild_treasurer.npc.snbt ~ ~ ~
execute if entity @e[tag=darkrpg_camp_npc_3,limit=1] run tellraw @a [{"text": "[Гильдия] ", "color": "gold"}, {"text": "Казначей гильдии прибыл в лагерь.", "color": "gray"}]
kill @e[tag=darkrpg_camp_npc_3]
