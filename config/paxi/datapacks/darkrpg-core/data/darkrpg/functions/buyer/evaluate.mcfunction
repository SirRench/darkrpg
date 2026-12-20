scoreboard players set #units darkrpg.temp 0
function darkrpg:buyer/price_table
scoreboard players set #copper darkrpg.temp 0
execute if score #units darkrpg.temp matches 0 run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Этот предмет я не покупаю.","color":"gray"}]
execute if score #units darkrpg.temp matches 1.. run function darkrpg:buyer/pay
