execute if score #pay_c darkrpg.temp matches 1.. run give @s coinsje:copper_coin 1
execute if score #pay_c darkrpg.temp matches 1.. run scoreboard players remove #pay_c darkrpg.temp 1
execute if score #pay_c darkrpg.temp matches 1.. run function darkrpg:buyer/pay_copper
