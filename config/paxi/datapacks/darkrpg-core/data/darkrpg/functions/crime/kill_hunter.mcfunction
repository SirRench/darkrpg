scoreboard players set @s darkrpg.kills_hunter 0
execute if score @s darkrpg.wanted matches 1.. run tellraw @s [{"text":"[Розыск] ","color":"red"},{"text":"Охотник за головами повержен. Розыск снижен.","color":"green"}]
execute if score @s darkrpg.wanted matches 1.. run scoreboard players remove @s darkrpg.wanted 1
execute if score @s darkrpg.wanted matches ..1 run function darkrpg:crime/calm_hunters
