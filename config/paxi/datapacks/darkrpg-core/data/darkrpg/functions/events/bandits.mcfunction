scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Разбойники!","color":"red"}
title @a subtitle {"text":"Засада на ночном тракте","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"На ночном тракте засада разбойников! Отбейтесь или бегите.","color":"gray"}]
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"red"}'}
summon minecraft:pillager ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Разбойник","color":"red"}'}
summon minecraft:vindicator ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Главарь разбойников","color":"dark_red"}'}
spreadplayers ~ ~ 2 16 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
