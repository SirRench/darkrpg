scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Гроза тракта!","color":"red"}
title @a subtitle {"text":"Сильнейшая шайка разбойников","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Сильнейшая шайка разбойников вышла на тракт!","color":"gray"}]
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Гроза тракта","color":"gray"}',Attributes:[{Name:"minecraft:generic.max_health",Base:32.0d}],Health:32.0f,ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник в железе","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник в железе","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
