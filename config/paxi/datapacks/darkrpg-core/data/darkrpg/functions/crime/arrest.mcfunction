function darkrpg:crime/calm_hunters
scoreboard players set #paid darkrpg.state 0
execute store result score #c_au darkrpg.temp run clear @s coinsje:gold_coin 0
execute store result score #c_fe darkrpg.temp run clear @s coinsje:iron_coin 0
execute store result score #c_cu darkrpg.temp run clear @s coinsje:copper_coin 0
execute if score #c_au darkrpg.temp matches 1.. run scoreboard players set #paid darkrpg.state 1
execute if score #paid darkrpg.state matches 0 if score #c_fe darkrpg.temp matches 2.. run scoreboard players set #paid darkrpg.state 2
execute if score #paid darkrpg.state matches 0 if score #c_cu darkrpg.temp matches 54.. run scoreboard players set #paid darkrpg.state 3
execute if score #paid darkrpg.state matches 1 run clear @s coinsje:gold_coin 1
execute if score #paid darkrpg.state matches 2 run clear @s coinsje:iron_coin 2
execute if score #paid darkrpg.state matches 3 run clear @s coinsje:copper_coin 54
scoreboard players set @s darkrpg.wanted 0
execute at @s run function darkrpg:crime/put_in_jail
