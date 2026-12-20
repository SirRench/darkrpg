scoreboard players add @s darkrpg.wanted 2
scoreboard players set @s darkrpg.kills_guard 0
execute if score @s darkrpg.wanted matches 5.. run scoreboard players set @s darkrpg.wanted 4
title @s actionbar [{"text":"Розыск +2: убийство стражника","color":"red"}]
execute if score @s darkrpg.wanted matches 4.. run function darkrpg:crime/arrest
