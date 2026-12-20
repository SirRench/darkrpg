tag @s add darkrpg_north_done
title @s times 10 80 20
title @s title {"text":"Северная корона","color":"blue"}
title @s subtitle {"text":"Лорды признали гильдию","color":"gray"}
tellraw @s [{"text":"[Северный лорд] ","color":"blue"},{"text":"Гильдия доказала верность Северу. Отныне её слово звучит в наших залах, а очаг под защитой короны.","color":"gray"}]
execute at @s run easy_npc preset import_new data darkrpg:easy_npc/preset/north_lord.npc.snbt ~2 ~ ~2
give @s coinsje:iron_coin 1
xp add @s 60 points
