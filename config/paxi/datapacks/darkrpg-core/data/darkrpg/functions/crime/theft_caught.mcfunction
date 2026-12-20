scoreboard players set @s darkrpg.cd_theft 30
scoreboard players add @s darkrpg.wanted 1
execute if score @s darkrpg.wanted matches 5.. run scoreboard players set @s darkrpg.wanted 4
tellraw @s [{"text": "[Стража] ", "color": "red"}, {"text": "Вас заметили за кражей из сундука! Розыск +1.", "color": "gray"}]
execute if score @s darkrpg.wanted matches 4.. run function darkrpg:crime/arrest
