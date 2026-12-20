title @a[tag=darkrpg.newcomer] times 5 100 20
title @a[tag=darkrpg.newcomer] title {"text":"Последний очаг","color":"gold"}
title @a[tag=darkrpg.newcomer] subtitle {"text":"Зал гильдии, таверна, двор с обелиском","color":"gray"}
tellraw @a[tag=darkrpg.newcomer] [{"text":"[Гильдия] ","color":"gold"},{"text":"Осмотрись: зал гильдии, таверна, тренировочный двор. Обелиск во дворе откроет дорогу между городами.","color":"gray"}]
tag @a[tag=darkrpg.newcomer] remove darkrpg.newcomer
