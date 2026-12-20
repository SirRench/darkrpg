execute at @e[tag=darkrpg_site_hub,limit=1] run setworldspawn ~-5 ~1 ~0
execute at @e[tag=darkrpg_site_hub,limit=1] run spawnpoint @a[tag=darkrpg.newcomer] ~-5 ~1 ~0
execute at @e[tag=darkrpg_site_hub,limit=1] run tp @a[tag=darkrpg.newcomer] ~-5 ~1 ~0
title @a[tag=darkrpg.newcomer] times 5 120 20
title @a[tag=darkrpg.newcomer] title {"text":"Последний очаг","color":"gold"}
title @a[tag=darkrpg.newcomer] subtitle {"text":"Зима. Снег и долгие ночи.","color":"gray"}
tellraw @a[tag=darkrpg.newcomer] [{"text":"[Последний очаг] ","color":"gold"},{"text":"Ты — последний, кто остался от гильдии авантюристов. Очаг ещё горит. Осмотрись и подготовься к зиме.","color":"gray"}]
schedule function darkrpg:build/hub/greeting 100t
schedule function darkrpg:story/ch1 160t
