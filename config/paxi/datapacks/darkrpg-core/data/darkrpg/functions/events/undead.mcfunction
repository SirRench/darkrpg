scoreboard players set #event_timer darkrpg.state 0
title @a times 5 60 15
title @a title {"text":"Тревога!","color":"red"}
title @a subtitle {"text":"Нежить у стен деревни!","color":"gray"}
tellraw @a [{"text":"[Событие] ","color":"red"},{"text":"Нежить напала на деревню! Защитите жителей.","color":"gray"}]
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:zombie ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:skeleton ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run summon minecraft:husk ~ ~ ~ {Tags:["darkrpg_event","darkrpg_spawn"],PersistenceRequired:1b}
execute at @e[type=minecraft:villager,distance=..36,sort=nearest,limit=1,tag=!darkrpg_service_npc] run spreadplayers ~ ~ 2 14 false @e[tag=darkrpg_spawn]
tag @e[tag=darkrpg_spawn] remove darkrpg_spawn
