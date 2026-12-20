scoreboard players set #paid darkrpg.state 0
execute store result score #c_cu darkrpg.temp run clear @s coinsje:copper_coin 0
execute store result score #c_fe darkrpg.temp run clear @s coinsje:iron_coin 0
execute if score #c_cu darkrpg.temp matches 27.. run scoreboard players set #paid darkrpg.state 1
execute if score #paid darkrpg.state matches 0 if score #c_fe darkrpg.temp matches 1.. run scoreboard players set #paid darkrpg.state 2
execute if score #paid darkrpg.state matches 1 run clear @s coinsje:copper_coin 27
execute if score #paid darkrpg.state matches 2 run clear @s coinsje:iron_coin 1
execute if score #paid darkrpg.state matches 1.. run scoreboard players remove @s darkrpg.wanted 1
execute if score @s darkrpg.wanted matches ..1 run function darkrpg:crime/calm_hunters
execute if score #paid darkrpg.state matches 1.. run tellraw @s [{"text":"[Стража] ","color":"gold"},{"text":"Штраф за розыск оплачен. Розыск снижен.","color":"gray"}]
execute if score #paid darkrpg.state matches 0 run tellraw @s [{"text":"[Стража] ","color":"red"},{"text":"Штраф не оплачен (27 меди или 1 железная). Розыск не спадает!","color":"gray"}]
