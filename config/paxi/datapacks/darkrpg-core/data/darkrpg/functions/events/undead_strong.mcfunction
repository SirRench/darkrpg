scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Восстание мёртвых!","color":"red"}
title @a subtitle {"text":"Орда нежити в железной броне","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Орда нежити в железной броне поднялась из земли!","color":"gray"}]
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Восставший вождь","color":"gray"}',Attributes:[{Name:"minecraft:generic.max_health",Base:32.0d}],Health:32.0f,ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}],HandItems:[{id:"minecraft:iron_sword",Count:1b},{}]}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Мертвец в шлеме","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Мертвец в шлеме","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Скелет в шлеме","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:husk ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Железный гуск","color":"gray"}',ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
