execute if score #pay_i darkrpg.temp matches 1.. run give @s coinsje:iron_coin 1
execute if score #pay_i darkrpg.temp matches 1.. run scoreboard players remove #pay_i darkrpg.temp 1
execute if score #pay_i darkrpg.temp matches 1.. run function darkrpg:buyer/pay_iron
