scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Вооружённые разбойники!","color":"red"}
title @a subtitle {"text":"В шайке есть железное снаряжение","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"На тракте вооружённые разбойники в железе!","color":"gray"}]
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник в железе","color":"gray"}',ArmorItems:[{},{},{id:"minecraft:iron_chestplate",Count:1b},{id:"minecraft:iron_helmet",Count:1b}]}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"gray"}'}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
