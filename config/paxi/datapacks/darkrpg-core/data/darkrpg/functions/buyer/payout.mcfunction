scoreboard players operation #pay_g darkrpg.temp = #copper darkrpg.temp
scoreboard players operation #pay_g darkrpg.temp /= #eightyone darkrpg.state
scoreboard players operation #rem darkrpg.temp = #copper darkrpg.temp
scoreboard players operation #rem darkrpg.temp %= #eightyone darkrpg.state
scoreboard players operation #pay_i darkrpg.temp = #rem darkrpg.temp
scoreboard players operation #pay_i darkrpg.temp /= #nine darkrpg.state
scoreboard players operation #pay_c darkrpg.temp = #rem darkrpg.temp
scoreboard players operation #pay_c darkrpg.temp %= #nine darkrpg.state
item replace entity @s weapon.mainhand with minecraft:air
function darkrpg:buyer/pay_gold
function darkrpg:buyer/pay_iron
function darkrpg:buyer/pay_copper
tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Сделка! Выручка: "},{"score":{"name":"#copper","objective":"darkrpg.temp"},"color":"gold"},{"text":" медных монет (выдано монетами разного достоинства).","color":"gray"}]
