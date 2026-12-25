scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Элитный отряд!","color":"red"}
title @a subtitle {"text":"Главарь разбойников с железной бронёй","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Элитный отряд разбойников перекрыл тракт!","color":"gray"}]
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Главарь разбойников","color":"gray"}',Attributes:[{Name:"minecraft:generic.max_health",Base:30.0d}],Health:30.0f,ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник в железе","color":"gray"}',ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
