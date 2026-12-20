title @s times 5 60 15
execute if score @s darkrpg.zone matches 0 run title @s title {"text":"Ничейные земли","color":"gray"}
execute if score @s darkrpg.zone matches 0 run title @s subtitle {"text":"Спорные земли между тремя коронами","color":"dark_gray"}
execute if score @s darkrpg.zone matches 1 run title @s title {"text":"Северная корона","color":"blue"}
execute if score @s darkrpg.zone matches 1 run title @s subtitle {"text":"Земли вечной зимы и суровых лордов","color":"gray"}
execute if score @s darkrpg.zone matches 2 run title @s title {"text":"Вольные города","color":"gold"}
execute if score @s darkrpg.zone matches 2 run title @s subtitle {"text":"Торговые города и наёмные отряды","color":"gray"}
execute if score @s darkrpg.zone matches 3 run title @s title {"text":"Древний предел","color":"green"}
execute if score @s darkrpg.zone matches 3 run title @s subtitle {"text":"Леса, руины и старая магия","color":"gray"}
scoreboard players operation @s darkrpg.zone_seen = @s darkrpg.zone
