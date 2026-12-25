scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Нежить в железе!","color":"red"}
title @a subtitle {"text":"Мертвецы закованы в железо","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Нежить в железной броне вышла на охоту!","color":"gray"}]
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Железный мертвец","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Скелет в шлеме","color":"gray"}',ArmorItems:[{},{},{},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:husk ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Железный гуск","color":"gray"}',ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
