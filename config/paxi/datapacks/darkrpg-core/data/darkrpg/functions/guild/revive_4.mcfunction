execute at @e[tag=darkrpg_camp_npc_4,limit=1] run easy_npc preset import_new data darkrpg:easy_npc/preset/guild_master.npc.snbt ~ ~ ~
execute if entity @e[tag=darkrpg_camp_npc_4,limit=1] run tellraw @a [{"text": "[Гильдия] ", "color": "gold"}, {"text": "Мастер гильдии прибыл в лагерь! Гильдия возрождена.", "color": "gold"}]
kill @e[tag=darkrpg_camp_npc_4]
