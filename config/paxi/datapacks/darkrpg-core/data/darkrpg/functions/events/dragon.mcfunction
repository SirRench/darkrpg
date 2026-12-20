scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Драконья тень","color":"dark_purple"}
title @a subtitle {"text":"Тени драконов кружат в ночном небе","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"dark_purple"},{"text":"Над головой кружат драконьи тени! Не задерживайтесь на открытом месте.","color":"gray"}]
summon minecraft:phantom ~8 ~12 ~8 {Tags:["darkrpg_event"],PersistenceRequired:1b,CustomName:'{"text":"Драконья тень","color":"dark_purple"}'}
summon minecraft:phantom ~-8 ~14 ~6 {Tags:["darkrpg_event"],PersistenceRequired:1b,CustomName:'{"text":"Драконья тень","color":"dark_purple"}'}
summon minecraft:phantom ~4 ~13 ~-9 {Tags:["darkrpg_event"],PersistenceRequired:1b,CustomName:'{"text":"Драконья тень","color":"dark_purple"}'}
