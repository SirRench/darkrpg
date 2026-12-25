scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Тревога!","color":"red"}
title @a subtitle {"text":"Нежить вышла к дороге","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Нежить вышла к дороге! Отбейся или беги.","color":"gray"}]
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
summon minecraft:husk ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
