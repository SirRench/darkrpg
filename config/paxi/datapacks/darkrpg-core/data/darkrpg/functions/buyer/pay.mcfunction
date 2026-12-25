execute store result score #cnt darkrpg.temp run data get entity @s SelectedItem.Count
scoreboard players operation #total darkrpg.temp = #cnt darkrpg.temp
scoreboard players operation #total darkrpg.temp *= #units darkrpg.temp
scoreboard players operation #copper darkrpg.temp = #total darkrpg.temp
scoreboard players operation #copper darkrpg.temp /= #sixtyfour darkrpg.state
execute if score #copper darkrpg.temp matches 0 run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Слишком мало: возьми стак или вещь подороже.","color":"gray"}]
execute if score #copper darkrpg.temp matches 1.. run function darkrpg:buyer/payout
