scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Караван на тракте","color":"gold"}
title @a subtitle {"text":"Странствующий торговец с охраной и товаром","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"gold"},{"text":"На тракте показался караван: торговец, вьючные ламы и охрана. Успей купить редкие товары!","color":"gray"}]
summon minecraft:wandering_trader ~ ~ ~ {Tags:["darkrpg_caravan","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Караванщик","color":"gold"}'}
summon minecraft:trader_llama ~ ~ ~ {Tags:["darkrpg_caravan","darkrpg_spawn"],PersistenceRequired:1b,Tame:1b,ChestedHorse:1b}
summon minecraft:trader_llama ~ ~ ~ {Tags:["darkrpg_caravan","darkrpg_spawn"],PersistenceRequired:1b,Tame:1b,ChestedHorse:1b}
summon minecraft:iron_golem ~ ~ ~ {Tags:["darkrpg_caravan","darkrpg_spawn"],PersistenceRequired:1b,CustomName:'{"text":"Охрана каравана","color":"gray"}'}
spreadplayers ~ ~ 2 14 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
