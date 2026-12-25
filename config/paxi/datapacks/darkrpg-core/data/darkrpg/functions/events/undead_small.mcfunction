scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Нежить рядом!","color":"red"}
title @a subtitle {"text":"Мертвецы вышли на охоту","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Рядом с тобой поднялась нежить!","color":"gray"}]
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Мертвец","color":"gray"}'}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Мертвец","color":"gray"}'}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Скелет","color":"gray"}'}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
