execute if score #pay_g darkrpg.temp matches 1.. run give @s coinsje:gold_coin 1
execute if score #pay_g darkrpg.temp matches 1.. run scoreboard players remove #pay_g darkrpg.temp 1
execute if score #pay_g darkrpg.temp matches 1.. run function darkrpg:buyer/pay_gold
