execute unless score @s darkrpg.cd_buyer matches 1.. run function darkrpg:buyer/sold_cd
execute unless data entity @s SelectedItem run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Возьми предмет в основную руку (ПКМ не нужно — просто держи в руке).","color":"gray"}]
execute if data entity @s SelectedItem run function darkrpg:buyer/evaluate
