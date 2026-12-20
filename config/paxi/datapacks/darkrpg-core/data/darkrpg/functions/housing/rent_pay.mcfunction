scoreboard players set #paid darkrpg.state 0
execute store result score #c_cu darkrpg.temp run clear @s coinsje:copper_coin 0
execute store result score #c_fe darkrpg.temp run clear @s coinsje:iron_coin 0
execute store result score #c_au darkrpg.temp run clear @s coinsje:gold_coin 0
execute if score #c_cu darkrpg.temp matches 27.. run scoreboard players set #paid darkrpg.state 1
execute if score #paid darkrpg.state matches 0 if score #c_fe darkrpg.temp matches 3.. run scoreboard players set #paid darkrpg.state 2
execute if score #paid darkrpg.state matches 0 if score #c_au darkrpg.temp matches 1.. run scoreboard players set #paid darkrpg.state 3
execute if score #paid darkrpg.state matches 1 run clear @s coinsje:copper_coin 27
execute if score #paid darkrpg.state matches 2 run clear @s coinsje:iron_coin 3
execute if score #paid darkrpg.state matches 3 run clear @s coinsje:gold_coin 1
execute if score #paid darkrpg.state matches 1.. run tellraw @s [{"text":"[Таверна] ","color":"gold"},{"text":"Комната снята, ночлег оплачен. Выспись как следует.","color":"gray"}]
execute if score #paid darkrpg.state matches 0 run tellraw @s [{"text":"[Таверна] ","color":"gold"},{"text":"Хозяин просит 27 меди (или 3 железных, или 1 золотую) за комнату. В следующий раз запасись монетами.","color":"gray"}]
